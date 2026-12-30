---
name: interview-soundbite
description: "访谈口播金句：文字驱动剪辑，先转写定位金句与观点，再用 B-roll 遮切口，适用于访谈、播客切片与知识口播。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "访谈口播金句"
  bgx-purpose: "interview-soundbite"
  bgx-protocol-range: "editing-skill/v1"
---

# 访谈口播金句

## 核心原则
- **文字优先**：先用 `manduo_analyze_source_audio(topWindows)` 锁定说话段，再调用 Any2Text 局部转写提取完整金句。
- 去掉过长静音与无意义停顿，但保持句意连贯，切口处可叠 B-roll 画面过渡。
- 背景配乐压低 16 dB 以上，确保人声清晰可辨。

## 字幕与配乐
按原话断句并校对人名，字幕避开人物下巴。用低密度伴奏，保留呼吸和句间停顿。
