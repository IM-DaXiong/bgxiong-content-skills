# -*- coding: utf-8 -*-
"""Validate a standard SKILL.md package. Profiles: format, author-current, publish."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from skill_lib import (
    publication_blocked,
    CURRENT_WORKFLOW,
    NAME_RE,
    SEMVER_RE,
    ROOT,
    host_tokens,
    load_hosts,
    load_skill,
    safe_rel,
)

sys.path.insert(0, str(Path(__file__).resolve().parent))


class Report:
    def __init__(self) -> None:
        self.findings: list[tuple[str, str, str]] = []

    def add(self, level: str, code: str, message: str) -> None:
        self.findings.append((level, code, message))

    def failed(self, profile: str) -> bool:
        if profile == "format":
            return any(level == "error" and code.startswith("FORMAT_") for level, code, _ in self.findings)
        if profile == "author-current":
            return any(level == "error" for level, code, _ in self.findings if not code.startswith("PUBLISH_"))
        return any(level == "error" for level, _, _ in self.findings)


def check_submission_language(raw: bytes, profile: dict) -> None:
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    policy = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if (not isinstance(policy, dict) or set(policy) != {"schemaVersion", "profileId", "checks"}
            or type(policy["schemaVersion"]) is not int or policy["schemaVersion"] != 1
            or policy["profileId"] != profile["profileId"] or not isinstance(policy["checks"], list)):
        raise ValueError("invalid language profile")
    modes = {key: row for row in profile["modes"] for key in row["modes"]}
    seen = set()
    for check in policy["checks"]:
        if not isinstance(check, dict) or set(check) != {"modes", "sections", "minHan", "minHanPercent"}:
            raise ValueError("invalid language check")
        for key, limit in (("minHan", 2**32 - 1), ("minHanPercent", 100)):
            if type(check[key]) is not int or not 1 <= check[key] <= limit:
                raise ValueError("invalid language threshold")
        for key in ("modes", "sections"):
            items = check[key]
            if (not isinstance(items, list) or not items or not all(isinstance(i, str) and i.strip() for i in items)
                    or len(set(items)) != len(items)):
                raise ValueError("invalid language " + key)
        for mode in check["modes"]:
            row = modes.get(mode)
            if (mode in seen or not row or row["descriptionLanguages"] != "english"
                    or not set(check["sections"]).issubset(row.get("sections", []))):
                raise ValueError("incompatible language mode")
            seen.add(mode)


def check_prompt_format(raw: bytes, name: str) -> None:
    def text(value: object) -> bool:
        return isinstance(value, str) and bool(value.strip())

    def texts(value: object) -> bool:
        return isinstance(value, list) and bool(value) and all(text(item) for item in value)

    value = json.loads(raw)
    if set(value) != {"schemaVersion", "skillId", "profileId", "targets", "modes", "fixtures"}:
        raise ValueError("invalid profile fields")
    if value["schemaVersion"] != 1 or value["skillId"] != name or not text(value["profileId"]):
        raise ValueError("invalid profile identity")
    if not isinstance(value["targets"], list) or not value["targets"]:
        raise ValueError("targets must be a nonempty list")
    for row in value["targets"]:
        if set(row) - {"canonicalTargetId", "providerKind", "modelIds", "adapterId", "operationId",
                       "workflowId", "workflowVersions", "workflowDigests", "modes", "ruleMode"}:
            raise ValueError("unknown target field")
        if not text(row.get("canonicalTargetId")):
            raise ValueError("canonical target identity is required")
        adapter = text(row.get("adapterId")) and text(row.get("operationId"))
        workflow = text(row.get("workflowId")) and texts(row.get("workflowVersions"))
        provider = text(row.get("providerKind")) and texts(row.get("modelIds"))
        digests = row.get("workflowDigests")
        if digests is not None and (not texts(digests) or any(
            len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest)
            for digest in digests
        )):
            raise ValueError("workflowDigests must contain verified SHA-256 values")
        if "modes" in row and not texts(row["modes"]):
            raise ValueError("target modes must be nonempty strings")
        if not (adapter or workflow or provider or digests):
            raise ValueError("target requires a complete stable identity")
    if not isinstance(value["modes"], list) or not value["modes"]:
        raise ValueError("modes must be a nonempty list")
    modes = set()
    for row in value["modes"]:
        declared = row.get("modes")
        if not texts(declared) or len(set(declared)) != len(declared) or modes.intersection(declared):
            raise ValueError("modes must be unique nonempty strings")
        if row.get("mediaSyntax") not in {"none", "h3", "qwen"}:
            raise ValueError("unknown media syntax")
        if row.get("descriptionLanguages") not in {"english", "followInput"}:
            raise ValueError("unknown description language rule")
        if row.get("timeNotation") not in {"secondsLabels", "unrestricted"}:
            raise ValueError("unknown time notation")
        if "sections" in row and not texts(row["sections"]):
            raise ValueError("sections must be nonempty strings")
        modes.update(declared)
    if any("ruleMode" in row and row["ruleMode"] not in modes for row in value["targets"]):
        raise ValueError("target ruleMode must name declared rules")
    statuses = set()
    for row in value["fixtures"]:
        if row.get("mode") not in modes or not isinstance(row.get("prompt"), str) or not text(row.get("source")):
            raise ValueError("fixture needs a supported mode, prompt and source")
        media = row.get("media", {})
        if set(media) != {"images", "videos", "audio"} or any(type(n) is not int or n < 0 for n in media.values()):
            raise ValueError("fixture media counts must be nonnegative integers")
        statuses.add(row.get("expected"))
    if statuses != {"match", "suggest", "unknown"}:
        raise ValueError("fixtures must cover match, suggest and unknown")


def check_package(package: Path, profile: str) -> Report:
    report = Report()
    skill_path = package / "SKILL.md"
    if not skill_path.is_file():
        report.add("error", "FORMAT_MISSING_SKILL", f"{package}: missing SKILL.md")
        return report
    try:
        meta, _body, files = load_skill(package)
    except Exception as exc:
        report.add("error", "FORMAT_FRONTMATTER", f"{package}: {exc}")
        return report
    name = meta.get("name", "")
    if not NAME_RE.match(name) or len(name) > 64:
        report.add("error", "FORMAT_NAME", f"{package}: name must be lowercase hyphenated, <=64")
    if name != package.name:
        report.add("error", "FORMAT_NAME_DIR", f"{package}: name {name} does not match directory")
    description = meta.get("description", "")
    if not description or len(description) > 1024:
        report.add("error", "FORMAT_DESCRIPTION", f"{package}: description required and <=1024")
    for rel in files:
        if not safe_rel(rel):
            report.add("error", "FORMAT_PATH", f"{package}: unsafe path {rel}")
    layout_rel = "references/layout.json"
    if layout_rel in files:
        try:
            layout = json.loads(files[layout_rel].decode("utf-8"))
        except Exception as exc:
            report.add("error", "FORMAT_LAYOUT", f"{package}: layout.json {exc}")
            layout = None
        if isinstance(layout, dict):
            views = layout.get("views")
            if views is not None and not isinstance(views, dict):
                report.add("error", "FORMAT_LAYOUT", f"{package}: views must be an object")
            anchor = layout.get("identityAnchor")
            if isinstance(views, dict) and anchor:
                for mode, slots in views.items():
                    if isinstance(slots, list) and slots and slots[0] != anchor:
                        report.add(
                            "error",
                            "FORMAT_LAYOUT",
                            f"{package}: {mode} must list identityAnchor first",
                        )
    prompt_format_rel = "references/prompt-format-rules.v1.json"
    language = "references/submission-language.v1.json"
    if language in files:
        try:
            check_submission_language(files[language], json.loads(files[prompt_format_rel]))
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            report.add("error", "FORMAT_PROMPT_RULES", f"{package}: {exc}")
    if prompt_format_rel in files:
        try:
            check_prompt_format(files[prompt_format_rel], name)
        except (ValueError, AttributeError, TypeError) as exc:
            report.add("error", "FORMAT_PROMPT_RULES", f"{package}: {exc}")
    if "bgx-quick-options" in meta:
        try:
            options = json.loads(meta["bgx-quick-options"])
            if not isinstance(options, list):
                raise ValueError("expected an array")
            labels = set()
            for row in options:
                if not isinstance(row, dict) or set(row) != {"label", "choices"}:
                    raise ValueError("expected label and choices")
                label, choices = row["label"], row["choices"]
                if not isinstance(label, str) or not label.strip() or label.strip() in labels:
                    raise ValueError("labels must be nonempty and unique")
                labels.add(label.strip())
                if not isinstance(choices, list) or not choices or any(
                    not isinstance(choice, str) or not choice.strip() for choice in choices
                ) or len({choice.strip() for choice in choices}) != len(choices):
                    raise ValueError("choices must be unique nonempty strings")
        except ValueError as exc:
            report.add("error", "FORMAT_QUICK_OPTIONS", f"{package}: {exc}")
    if profile == "format":
        return report
    policy = json.loads((ROOT / "contracts/snapshots/agent-skills/agent-skills.json").read_bytes())[
        "skillMetadataExtensions"]["program"]
    required = meta.get("name") in policy["requiredPackages"]
    marker = meta.get(policy["key"])
    if required or marker is not None:
        if marker != policy["currentValue"]:
            report.add("error", "AUTHOR_PROGRAM_VERSION", f"{package}: {policy['key']} must match the host program contract")
        if "manduo-roughcut" in host_tokens(meta):
            try:
                profile_data = json.loads((package / "profile.json").read_bytes())
                minimum = profile_data["minProgramVersion"]
                if (type(minimum) is not int or str(minimum) != marker
                        or profile_data["id"] != meta["name"] or profile_data["version"] != meta["version"]):
                    raise ValueError("mismatched editing profile identity or program version")
            except (OSError, ValueError, KeyError, TypeError) as error:
                report.add("error", "AUTHOR_PROGRAM_PROFILE", f"{package}: {error}")
    current, historical = load_hosts()
    tokens = host_tokens(meta)
    optimization_hosts = {
        "optimize-image-prompt", "image-photography-style", "multi-view",
        "clip-environment-prompt", "chapter-scene-design", "clip-frame-plan",
        "clip-frame-prompt", "optimize-segment", "video-prompt-projection",
        "video-photography-style", "clip-video-draft", "optimize-storyboard-shot",
        "scene-storyboard",
    }
    request_limit = meta.get("bgx-max-model-requests")
    if request_limit is not None or optimization_hosts.intersection(tokens):
        if not isinstance(request_limit, str) or not request_limit.isascii() or not request_limit.isdecimal() or not request_limit.lstrip("0"):
            report.add(
                "error", "AUTHOR_OPTIMIZE_REQUEST_LIMIT",
                f"{package}: bgx-max-model-requests must be a quoted positive integer",
            )
    minimum = meta.get("bgx-min-model-requests")
    if minimum is not None:
        low = minimum.lstrip("0")
        high = (request_limit or "").lstrip("0")
        if not minimum.isascii() or not minimum.isdecimal() or not low or (len(low), low) > (len(high), high):
            report.add("error", "AUTHOR_OPTIMIZE_REQUEST_MIN", f"{package}: invalid bgx-min-model-requests")
    if not tokens:
        report.add("error", "AUTHOR_HOSTS_EMPTY", f"{package}: bgx-hosts is empty")
    unknown = [token for token in tokens if token not in historical]
    if unknown:
        report.add("error", "AUTHOR_HOSTS_UNKNOWN", f"{package}: unknown hosts {unknown}")
    stale = [token for token in tokens if token not in current]
    if stale:
        report.add(
            "error" if profile == "author-current" else "warning",
            "AUTHOR_HOSTS_NOT_CURRENT",
            f"{package}: hosts not in currentAuthoringHosts {stale}",
        )
    workflow = meta.get("bgx-workflow", "")
    if workflow != CURRENT_WORKFLOW:
        report.add(
            "warning" if profile == "format" else "error",
            "AUTHOR_WORKFLOW",
            f"{package}: current execution requires bgx-workflow {CURRENT_WORKFLOW}; import may still be readable",
        )
    if profile != "publish":
        return report
    version = meta.get("version", "")
    if not SEMVER_RE.match(version):
        report.add("error", "PUBLISH_VERSION", f"{package}: publish requires MAJOR.MINOR.PATCH")
    if publication_blocked(meta):
        report.add("error", "PUBLISH_BLOCKED", f"{package}: blocked_pending_legal")
    rights = ROOT / "docs" / "maintenance" / "SOURCES-AND-RIGHTS.md"
    if not rights.is_file():
        report.add("error", "PUBLISH_RIGHTS", f"{package}: missing rights record")
    return report


def packages_under(root: Path) -> list[Path]:
    found = []
    if (root / "SKILL.md").is_file():
        return [root]
    for path in sorted(root.rglob("SKILL.md")):
        found.append(path.parent)
    return found


def main(argv: list[str]) -> int:
    profile = "author-current"
    args = argv[1:]
    if "--profile" in args:
        index = args.index("--profile")
        profile = args[index + 1]
        del args[index : index + 2]
    if "--all" in args:
        args.remove("--all")
    if not args:
        print("usage: validate_skill.py <package-or-root> [--all] [--profile format|author-current|publish]", file=sys.stderr)
        return 2
    if profile not in {"format", "author-current", "publish"}:
        print("unknown profile", file=sys.stderr)
        return 2
    failed = False
    for arg in args:
        root = Path(arg)
        if not root.is_absolute():
            root = ROOT / root
        targets = [root] if (root / "SKILL.md").is_file() else packages_under(root)
        if not targets:
            print(f"FAIL no SKILL.md under {root}", file=sys.stderr)
            failed = True
            continue
        for package in targets:
            report = check_package(package, profile)
            if report.failed(profile):
                failed = True
                for level, code, message in report.findings:
                    if level == "error" or (profile != "format" and level == "warning" and code == "AUTHOR_WORKFLOW"):
                        print(f"{level.upper()} {code} {message}")
            else:
                print(f"OK {package.relative_to(ROOT) if package.is_relative_to(ROOT) else package} {profile}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main(sys.argv))
