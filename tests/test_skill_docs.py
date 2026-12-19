# -*- coding: utf-8 -*-
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from skill_lib import ROOT


class CoverageTests(unittest.TestCase):
    def test_catalog_pages_exist(self):
        catalog = json.loads((ROOT / "catalog" / "packages.json").read_text(encoding="utf-8"))
        self.assertGreater(len(catalog["packages"]), 0)
        for item in catalog["packages"]:
            self.assertTrue((ROOT / "docs" / "skills" / f"{item['name']}.zh-CN.md").is_file())
            desc = json.loads((ROOT / "catalog" / "descriptions" / f"{item['name']}.zh-CN.json").read_text(encoding="utf-8"))
            self.assertNotEqual(desc["observedEvidence"]["status"], "measured")
            self.assertIsNone(desc["download"])

    def test_online_pages_link_current_packages(self):
        pages = ROOT / "docs" / "skills"
        index = (pages / "INDEX.zh-CN.md").read_text(encoding="utf-8")
        online = index.split("## 可在线安装\n", 1)[1].split("\n## ", 1)[0]
        catalog = json.loads((ROOT / "catalog" / "packages.json").read_text(encoding="utf-8"))
        base = "https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/"
        linked = set()
        for item in catalog["packages"]:
            name, version = item["name"], item["version"]
            filename = f"{name}.zh-CN.md"
            with self.subTest(name=name):
                self.assertIn(f"]({filename})", index)
                page = (pages / filename).read_text(encoding="utf-8")
                current = f"]({base}{name}-{version}.zip)" in page
                self.assertEqual(current, f"]({filename})" in online)
                if current:
                    linked.add(name)
                    self.assertNotIn("没有公开安装包下载地址", page)
                    self.assertNotIn("当前源码版本尚未发布安装包", page)
        self.assertTrue(linked)


if __name__ == "__main__":
    unittest.main()
