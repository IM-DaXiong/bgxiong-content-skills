# -*- coding: utf-8 -*-
"""Character budgets and mode-resource selection for the 2026-12-06 prompt skill slim."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills"


def body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4 :].lstrip("\n")
    return text


def chars(*parts: Path) -> int:
    return sum(len(body(path)) for path in parts)


def test_h3_dedicated_and_manual_budgets():
    package = ROOT / "h3-prompt-writing"
    skill = package / "SKILL.md"
    lines = package / "references" / "lines-en.md"
    ref = package / "references" / "ref-lines-en.md"
    manual = package / "references" / "manual-base-en.md"
    manual_ref = package / "references" / "manual-ref-en.md"
    assert len(body(skill)) <= 1800
    assert len(body(lines)) <= 2600
    assert len(body(ref)) <= 1600
    assert chars(skill, lines) <= 4400
    assert chars(skill, lines, ref) <= 6000
    assert chars(skill, manual) <= 6500
    assert chars(skill, manual_ref) <= 9000
    assert body(package / "references" / "base-en.txt") == body(lines)
    assert body(package / "references" / "ref-en.txt") == body(ref)
    text = body(skill)
    assert "走！" in text
    assert "barefoot" in text
    assert "N/A" in text


def test_mode_subsets_stay_inside_their_caps():
    seedance = ROOT / "seedance-prompt-writing"
    for name in ("mode-text.md", "mode-frame.md", "mode-reference.md"):
        assert chars(seedance / "SKILL.md", seedance / "references" / name) <= 2400
    assert "参考音频" not in body(seedance / "references" / "mode-text.md")
    assert "音色参考" in body(seedance / "references" / "mode-reference.md")
    wan = ROOT / "wan-prompt-writing"
    for name in ("mode-text.md", "mode-first.md", "mode-ends.md", "mode-reference.md"):
        assert chars(wan / "SKILL.md", wan / "references" / name) <= 1300
    kling = ROOT / "kling-prompt-writing"
    assert chars(kling / "SKILL.md", kling / "references" / "classic.md") <= 2000
    assert chars(kling / "SKILL.md", kling / "references" / "omni.md") <= 1900
    assert "2,500" in body(kling / "SKILL.md")
    assert "3,072" in body(kling / "SKILL.md")
    assert "3,073" in body(kling / "SKILL.md")
    assert "待编辑视频" in body(kling / "references" / "omni.md")
    assert chars(ROOT / "generic-video-prompt-writing" / "SKILL.md") <= 900
    assert chars(ROOT / "h3-multi-reference-content" / "SKILL.md") <= 900


def test_image_packages_keep_format_rules_inside_caps():
    h3 = body(ROOT / "h3-image-prompt-writing" / "SKILL.md")
    assert len(h3) <= 1800
    assert "40850901ab938303b5274122b5f305ebc5b75c80" in h3
    assert "原空格" in h3
    seedream = body(ROOT / "seedream-5-5-prompt-writing" / "SKILL.md")
    assert len(seedream) <= 1300
    assert "灯罩" in seedream
    qwen = body(ROOT / "qwen-image-2-1-prompt-writing" / "SKILL.md")
    assert len(qwen) <= 2000
    assert "<image1>" in qwen and "<image2>" in qwen

def test_h3_final_language_applies_to_body_and_expression():
    package = ROOT / "h3-prompt-writing"
    refs = package / "references"
    actual = body(refs / "video-body.md")
    for rule in ("每一段描述必须用英文", "主体定义、摘要", "逐段检查 body", "只有标题是英文、正文仍是中文时不合格", "对白、旁白、歌词和画内文字逐字保留", "<d>[Chinese] 走！</d>"):
        assert rule in actual
    for resource in ("manual-base-en.md", "manual-ref-en.md", "lines-en.md", "base-en.txt"):
        text = body(refs / resource)
        assert "every section" in text and "unless the user asks" not in text
        assert "未指定" not in text
