"""Check the four distributable methods, including custom selection without annexes."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from skill_lib import load_skill, package_digest, host_tokens
from validate_skill import check_package


def test_methods():
    catalog = json.loads((ROOT / "catalog/packages.json").read_bytes())["packages"]
    for model in ("happywan", "kling"):
        for suffix, host in (("multi-reference-content", "optimize-segment"),
                             ("prompt-writing", "video-prompt-projection")):
            name = f"{model}-{suffix}"
            row, = [r for r in catalog if r["name"] == name]
            path = ROOT / row["path"]
            assert not check_package(path, "publish").failed("publish")
            meta, body, files = load_skill(path)
            assert meta["bgx-expansion"] == "preserve"
            assert meta["version"] == row["version"]
            assert package_digest(files) == row["packageDigest"]
            assert host_tokens(meta) == row["hosts"] == [host]
            assert all(word in body for word in ("音色", "末态", "原话", "编辑"))
            assert len(body) <= 900


def test_manual_format_body_is_self_contained():
    def body(model):
        return load_skill(ROOT / "skills" / f"{model}-prompt-writing")[1]
    assert "@图1、@视频1、@图2、@音频1" in body("happywan")
    assert all(k in body("happywan") for k in ("首帧", "仅尾帧", "首尾帧", "延长", "不重复写标签"))
    assert all(k in body("kling") for k in ("Classic", "Omni", "关键帧", "不自行开启", "待编辑视频"))
