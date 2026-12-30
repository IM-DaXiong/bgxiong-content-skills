---
name: highlight-cinematic
description: "通用质感高光快剪：适用于婚礼预告、旅行集锦、活动回顾，强调起承转合、高帧率升格慢放与关键原声金句。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "质感高光快剪"
  bgx-purpose: "highlight-cinematic"
  bgx-protocol-range: "editing-skill/v1"
---

# 质感高光快剪

## 叙事结构
1. 开场钩子：用环境建立或最具氛围感的动态画面快速定调。
2. 细节推进：穿插特写（物件、光影、手部动作、环境纹理）。
3. 情绪高潮：优先选用稳定推镜、人物互动或高帧率升格慢放镜头。
4. 温暖收尾：停在眼神、笑容、远景或有余韵的定格情绪上。

## 选镜与避坑
- 主动跳过工作人员闯镜、镜头遮挡、严重失焦、强眩光和剧烈甩镜。
- 对 10-bit Log 灰片使用 `previewLut: "auto_rec709"` 预览核对肤色与曝光。
- 若存在精彩对白/誓词/欢呼，保留 1–2 句短原声钩子并将配乐压低约 14 dB。

## 字幕与配乐
片名在留白处短暂出现。配乐从温暖铺陈过渡到情绪高潮，人物说话时压低配乐。
