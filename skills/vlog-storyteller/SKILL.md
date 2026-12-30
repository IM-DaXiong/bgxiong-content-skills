---
name: vlog-storyteller
description: "同期声故事 Vlog：保留强时序性、自然现场环境音与有趣对白，适用于旅行、探店与日常记录。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "同期声故事 Vlog"
  bgx-purpose: "vlog-storyteller"
  bgx-protocol-range: "editing-skill/v1"
---

# 同期声故事 Vlog

## 核心原则
- 按真实时间线推进“出发 → 过程 → 小插曲/互动 → 收获收尾”。
- 优先调用 `manduo_analyze_source_audio` 锁定有说话和笑声的段落，再按需局部转写提取自然对白。
- 优先使用干净硬切（J/L-cut 更佳），保留真实感与现场氛围。

## 字幕与配乐
用同期声串起故事，按语义断句。配乐在转场时接入，保留有意义的生活环境声。
