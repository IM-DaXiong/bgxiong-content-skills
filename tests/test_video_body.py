"""Offline verification of the complete single-body method packages."""
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_packages import build_one
from skill_lib import load_skill, package_digest
from validate_skill import check_package


def test_video_body_packages(tmp_path):
    catalog = json.loads((ROOT / "catalog/packages.json").read_bytes())["packages"]
    profiles = set()
    for row in catalog:
        if "video-prompt-projection" not in row["hosts"]:
            continue
        package = ROOT / row["path"]
        meta, _, files = load_skill(package)
        assert not check_package(package, "publish").failed("publish")
        assert row["version"] == meta["version"]
        assert row["packageDigest"] == package_digest(files)
        method = files["references/video-body.md"].decode()
        assert method.strip() and "lines[]" not in method and "编译器" not in method
        rules = json.loads(files["references/video-cites.json"])
        assert rules["schemaVersion"] == 1
        profile = rules["profile"]
        assert profile not in profiles
        profiles.add(profile)
        assert rules["imageIncludesFrames"] == (profile == "kling@1")
        templates = rules["templates"]
        assert set(templates) <= {"image", "video", "audio"}
        assert all(t.count("{n}") == 1 for t in templates.values())
        assert len(set(templates.values())) == len(templates)
        if profile == "ltx@1":
            assert "optimize-segment" in row["hosts"]
            assert "coversContent" not in rules
        else:
            source = ROOT / "skills" / rules["coversContent"]
            assert rules["coversContentDigest"] == package_digest(load_skill(source)[2])
        path = tmp_path / f"{package.name}.zip"
        assert build_one(package, path)["packageDigest"] == row["packageDigest"]
        with zipfile.ZipFile(path) as archive:
            for name, data in files.items():
                assert archive.read(f"{package.name}/{name}") == data
    assert profiles == {f"{p}@1" for p in ("kling", "wan", "generic", "h3", "ltx", "seedance", "happywan")}
