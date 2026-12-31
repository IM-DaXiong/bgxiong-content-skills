import hashlib
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_packages import build_one
from skill_lib import load_hosts, load_skill, package_digest
from validate_skill import check_package


NAME = "video-person-edit"
PACKAGE = ROOT / "skills" / NAME


class VideoPersonEditTests(unittest.TestCase):
    def setUp(self):
        self.meta, self.body, self.files = load_skill(PACKAGE)
        self.examples = [json.loads(raw) for raw in re.findall(r"```json\n(.+?)\n```", self.body, re.S)]

    def test_accepted_current_host_and_complete_activation(self):
        self.assertIn("creator-video-edit", load_hosts()[0])
        self.assertEqual(self.meta["bgx-hosts"], "creator-video-edit")
        self.assertEqual(self.meta["bgx-workflow"], "clips-v1")
        for profile in ("author-current", "publish"):
            report = check_package(PACKAGE, profile)
            self.assertFalse(report.failed(profile), report.findings)
        snapshot = ROOT / "contracts/snapshots/agent-skills/agent-skills.json"
        budgets = json.loads(snapshot.read_bytes())["budgets"]
        self.assertLessEqual(len(self.body), budgets["activationBodyMaxChars"]["value"])

    def test_catalog_and_reproducible_zip_contain_only_the_verified_instructions(self):
        rows = json.loads((ROOT / "catalog/packages.json").read_bytes())["packages"]
        row, = [row for row in rows if row["name"] == NAME]
        self.assertEqual(row["packageDigest"], package_digest(self.files))
        description = json.loads((ROOT / f"catalog/descriptions/{NAME}.zh-CN.json").read_bytes())
        self.assertEqual(description["version"], self.meta["version"])
        self.assertEqual(description["scenario"], self.meta["description"])
        self.assertEqual(description["hosts"], row["hosts"])
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / f"{NAME}-{row['version']}.zip"
            first = build_one(PACKAGE, path)
            self.assertEqual(first, build_one(PACKAGE, path))
            self.assertEqual(first["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertEqual(first["packageDigest"], row["packageDigest"])
            with ZipFile(path) as z:
                self.assertEqual(z.namelist(), [f"{NAME}/SKILL.md"])
                self.assertEqual(z.read(z.namelist()[0]), self.files["SKILL.md"])

    def test_one_exact_resource_and_a_separate_receipt_for_each_comparison(self):
        program, review = self.examples
        self.assertEqual(self.meta["bgx-min-program-version"], "1")
        self.assertEqual(program["programVersion"], 1)
        self.assertTrue(program["catalogRev"] and program["programId"])
        step, = program["steps"]
        self.assertEqual(step["op"], "resource.get")
        self.assertEqual(program["return"], {"$ref": step["id"] + "#"})
        self.assertNotIn("callContext", step["args"])
        self.assertNotIn("capabilities.get", self.body)
        self.assertNotIn("schemaToolIds", self.body)
        request = {**step["args"], "callContext": program["callContext"]}
        source, = request["refs"]
        self.assertEqual(source["kind"], "mediaVersion")
        self.assertEqual(set(source["owner"]), {"kind", "workspaceId", "nodeId"})
        self.assertTrue(request["callContext"]["includeImageContent"])
        self.assertTrue(request["callContext"]["requestRef"])
        self.assertEqual(set(request["videoReview"]), {"timestampsMs"})
        self.assertEqual(len(set(request["videoReview"]["timestampsMs"])), 3)
        self.assertEqual(set(review), {"sourceProof", "taskId", "versionId",
                                       "comparisons", "verdict", "summary"})
        self.assertEqual(review["verdict"], "pass")
        self.assertGreaterEqual(len(review["comparisons"]), 4)
        refs = []
        for pair in review["comparisons"]:
            self.assertEqual(set(pair), {"before", "after"})
            refs.extend(pair.values())
        self.assertEqual(len(refs), len(set(refs)))

    def test_track_then_review_before_adoption_and_stop_on_missing_evidence(self):
        stages = ["creator_describe", "video.edit.capabilities.list", "resource.get",
                  "writeBack.reviewSource={ref,sourceProof}", "video.edit.seed", "seedTaskId",
                  "video.edit.trajectory", "action.action=initial", "cursor:nextCursor", "anchor:null",
                  "video.edit.submit", "trajectoryFreeze=", "video.edit.task.get", "state=succeeded",
                  "resultVersionRef", "videoReview.crop", "request.checkpoint",
                  "reviewGuard={sourceProof,expectedActiveVersionId,taskId,reviewRef}", "change.apply"]
        positions = []
        for stage in stages:
            positions.append(self.body.index(stage, positions[-1] + 1 if positions else 0))
        self.assertEqual(positions, sorted(positions))
        for condition in ("禁止删字段重试", "换到右侧仍跟原人", "不再 apply", "否则 discard",
                          "三等分", "相同时间和相同", "未收到图", "incomplete", "旁人误改",
                          "禁止改用普通选版", "不重复提交", "不改动作"):
            self.assertIn(condition, self.body)
