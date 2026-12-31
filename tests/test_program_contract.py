import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from skill_lib import load_skill, package_digest
from validate_skill import check_package


class ProgramSkillTests(unittest.TestCase):
    def test_six_program_methods_and_the_unaffected_h3_projection(self):
        contract = json.loads((ROOT / "contracts/snapshots/agent-skills/agent-skills.json").read_bytes())
        program = contract["skillMetadataExtensions"]["program"]
        inventory = json.loads((ROOT / "catalog/packages.json").read_bytes())["packages"]
        self.assertEqual(len(program["requiredPackages"]), 6)
        for row in inventory:
            name = row["name"]
            if name not in program["requiredPackages"]:
                self.assertNotIn("minProgramVersion", row)
                continue
            meta, body, files = load_skill(ROOT / row["path"])
            self.assertEqual(meta[program["key"]], program["currentValue"])
            self.assertEqual(str(row["minProgramVersion"]), meta[program["key"]])
            self.assertEqual(package_digest(files), row["packageDigest"])
            self.assertEqual(meta["version"], row["version"])
            self.assertFalse(check_package(ROOT / row["path"], "publish").failed("publish"))
            if "manduo-roughcut" not in row["hosts"]:
                continue
            profile = json.loads(files["profile.json"])
            self.assertEqual((profile["id"], profile["version"], profile["minProgramVersion"]),
                             (name, row["version"], 1))
            example, = re.findall(r"\x60{3}json\n(.+?)\n\x60{3}", body, re.S)
            parsed = json.loads(example)
            self.assertEqual(parsed["programVersion"], 1)
            self.assertEqual(parsed["steps"][0]["op"], "manduo_get_skill")
            self.assertEqual(parsed["steps"][0]["args"]["skillId"], name)
            self.assertEqual(parsed["return"], {"$ref": "style#"})
            self.assertNotIn("callContext", parsed)
            for entry in ("find", "describe", "check", "read", "run"):
                self.assertIn("manduo_" + entry, body)
        meta, body, _ = load_skill(ROOT / "skills/h3-prompt-writing")
        self.assertNotIn(program["key"], meta)
        self.assertIn("canvas.model.describe", body)
        self.assertNotIn("tools/call", body)

    def test_old_skill_is_readable_but_fails_execution_readiness(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "event-recap-fast"
            shutil.copytree(ROOT / "skills" / folder.name, folder)
            path = folder / "SKILL.md"
            original = path.read_text(encoding="utf8")
            for value in ["", '  bgx-min-program-version: "2"']:
                path.write_text(original.replace('  bgx-min-program-version: "1"', value), encoding="utf8")
                self.assertFalse(check_package(folder, "format").failed("format"))
                self.assertTrue(check_package(folder, "author-current").failed("author-current"))
                self.assertTrue(check_package(folder, "publish").failed("publish"))
            path.write_text(original, encoding="utf8")
            profile = folder / "profile.json"
            data = json.loads(profile.read_bytes())
            data["minProgramVersion"] = True
            profile.write_text(json.dumps(data), encoding="utf8")
            self.assertTrue(check_package(folder, "publish").failed("publish"))
