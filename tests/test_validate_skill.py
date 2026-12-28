# -*- coding: utf-8 -*-
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from skill_lib import package_digest
from validate_skill import check_package, check_submission_language

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT.parent / "bgxiong-ai-story" / "packages" / "app-contracts" / "v1" / "agent-skills.json"


class DigestTests(unittest.TestCase):
    def test_golden_vectors(self):
        data = json.loads(CONTRACT.read_text(encoding="utf-8"))
        for vector in data["packageDigest"]["goldenVectors"]:
            files = {item["path"]: item["utf8"].encode("utf-8") for item in vector["files"]}
            self.assertEqual(package_digest(files), vector["digest"])


class ValidateTests(unittest.TestCase):
    def write_package(self, folder: Path, body: str) -> None:
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(body, encoding="utf-8")

    def test_request_minimum(self):
        for minimum, valid in [(None, True), ('"3"', True), ('"0"', False), ('"7"', False), ('"1.5"', False), ("3", False)]:
            with self.subTest(minimum=minimum), tempfile.TemporaryDirectory() as tmp:
                package = Path(tmp) / "method"
                declaration = f"  bgx-min-model-requests: {minimum}\n" if minimum is not None else ""
                self.write_package(package, '---\nname: method\ndescription: Method\nmetadata:\n  version: "1.0.0"\n  bgx-workflow: clips-v1\n  bgx-hosts: optimize-segment\n  bgx-max-model-requests: "6"\n' + declaration + '---\n\nMethod.\n')
                report = check_package(package, "publish")
                self.assertEqual(not report.failed("publish"), valid, report.findings)

    def test_quick_options_are_optional_and_package_independent(self):
        good = '[{"label":"Weather","choices":["Rain","Snow"]}]'
        for raw, valid in [(None, True), (good, True), ("{}", False), (good.replace("Snow", "Rain"), False)]:
            with self.subTest(raw=raw), tempfile.TemporaryDirectory() as tmp:
                package = Path(tmp) / "method"
                declaration = f"  bgx-quick-options: '{raw}'\n" if raw is not None else ""
                self.write_package(package, "---\nname: method\ndescription: Method\nmetadata:\n" + declaration + "---\n\nMethod.\n")
                findings = check_package(package, "format").findings
                self.assertEqual(not any(code == "FORMAT_QUICK_OPTIONS" for _, code, _ in findings), valid)

    def test_format_rejects_bad_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "Bad Name"
            self.write_package(
                package,
                "---\nname: Bad Name\ndescription: x\n---\n\n# T\n",
            )
            report = check_package(package, "format")
            self.assertTrue(report.failed("format"))

    def test_author_current_rejects_old_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "old-flow"
            self.write_package(
                package,
                "---\nname: old-flow\ndescription: old\nmetadata:\n  bgx-workflow: legacy-v0\n  bgx-hosts: multi-view\n---\n\n# T\n",
            )
            report = check_package(package, "author-current")
            self.assertTrue(any(code == "AUTHOR_WORKFLOW" for _, code, _ in report.findings))

    def test_publish_checks_status_not_model_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / "h3-prompt-writing"
            self.write_package(
                package,
                "---\nname: h3-prompt-writing\ndescription: blocked\nmetadata:\n  version: \"1.0.0\"\n  bgx-workflow: clips-v1\n  bgx-hosts: video-prompt-projection\n  bgx-max-model-requests: \"3\"\n---\n\n# T\n",
            )
            report = check_package(package, "publish")
            self.assertFalse(report.failed("publish"), report.findings)
            skill = package / "SKILL.md"
            text = skill.read_text(encoding="utf-8")
            skill.write_text(text.replace('metadata:', 'metadata:\n  bgx-redistribution: blocked_pending_legal'), encoding="utf-8")
            report = check_package(package, "publish")
            self.assertTrue(any(code == "PUBLISH_BLOCKED" for _, code, _ in report.findings))


if __name__ == "__main__":
    unittest.main()


class SubmissionLanguageTests(unittest.TestCase):
    def test_policy_contract(self):
        root = ROOT / "skills/h3-prompt-writing/references"
        profile = json.loads((root / "prompt-format-rules.v1.json").read_bytes())
        data = json.loads((root / "submission-language.v1.json").read_bytes())
        check, other = data["checks"]
        for checks in ([], [check, other]):
            check_submission_language(json.dumps(dict(data, checks=checks)).encode(), profile)
        for changes in (dict(minHan=True), dict(minHan=0), dict(minHan=2**32), dict(minHanPercent=101),
                        dict(modes=[]), dict(sections=["bad"]), dict(extra=0), dict(modes=other["modes"])):
            with self.assertRaises(ValueError):
                check_submission_language(json.dumps(dict(data, checks=[dict(check, **changes), other])).encode(), profile)
