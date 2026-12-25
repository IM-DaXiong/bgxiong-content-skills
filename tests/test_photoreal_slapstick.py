"""Regression checks on the actual examples shipped to the prompt writer."""
from pathlib import Path
import re

TEXT = (Path(__file__).resolve().parents[1] / "skills" / "photoreal-slapstick-comedy" / "SKILL.md").read_text(encoding="utf-8")


def example(label):
    return TEXT.split(f"**{label}**\n\n", 1)[1].split("\n\n", 1)[0]


def test_expression_only_keeps_geometry_in_the_deliverable():
    prompt = example("短稿示例（只改表情）")
    eyes, jaw, surface, preserved, *_ = prompt.split("。")
    assert "镜框" in eyes and "眼白" in eyes and "小黑瞳" in eyes
    assert "领口" in jaw and "高约为宽两倍" in jaw and "收窄" in jaw
    assert "眼睑" in surface and "毛孔" in surface
    assert all(word in preserved for word in ("眼镜位置", "姿势", "机位", "背景", "光线"))
    assert not re.search("鼓腮|鱼眼|掀起|扑向|L[123]|九宫格", prompt)


def test_smile_uses_horizontal_compression_and_mismatched_eyes():
    prompt = example("短稿示例（气到反笑）")
    assert "左眼" in prompt and "右眼" in prompt and "斜线" in prompt
    assert "耳根" in prompt and "横贯" in prompt and "下巴压" in prompt
    assert "真人" in prompt and "镜框" not in prompt and "领口" not in prompt


def test_shock_motion_matches_still_before_recoil():
    prompt = example("惊吓示例")
    beats = ["顶满镜框", "往领口坠", "收窄", "长椭圆", "停一拍", "弹回"]
    positions = [prompt.index(beat) for beat in beats]
    assert positions == sorted(positions)
    assert "首帧已在峰值" in TEXT


def test_default_and_explicit_limits_are_separate():
    assert re.search(r"\| L3 .*默认的单人表情", TEXT)
    assert re.search(r"\| L1 .*仅用户明确要求", TEXT)
    assert "只改眼睛" in TEXT and "只改表情" in TEXT
    assert "默认单张" in TEXT and "没有成图时只检查文字" in TEXT
