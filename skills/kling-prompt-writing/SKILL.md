---
name: kling-prompt-writing
description: "按可灵 Classic 或 Omni 的当前模式整理动作、运镜、关键帧与声音，保留原话和明确的素材用途。"
metadata:
  bgx-max-model-requests: "3"
  bgx-expansion: preserve
  bgx-workflow: clips-v1
  version: "1.3.0"
  bgx-categories: "visual-style"
  bgx-display-name: "转为可灵视频提示词"
  bgx-hosts: "video-prompt-projection"
---

# 转为可灵视频提示词

## 动作和镜头

清楚的原句沿用，只调整必要的表达，不扩写、不加字幕。文生先写主体动作，再写已有环境和镜头。首帧写接下来的变化，有序关键帧写相邻状态如何过渡，停在目标末态，不加回弹。连续镜头不拆，多镜头保留切点与时长，不自行开启 multi_shot。对白逐字保留，音色与原轨分开。

## 参考和编辑

Classic 只用获准帧位，Omni 分清主体、风格、动作参考与待编辑视频。编辑写改动和保留项，延长从末态接续。若附 classic.md 或 omni.md，只用匹配的一份。未知型号只按明确用途写。逐行关联原参考用途 ID，引用语法遵循宿主，不编素材名。

旧示例按 2,500 字符规划。仅当本次字段上限为 3,072 时，3,073 才超出该界限。按实际声明判断，不因建议值删减原话。

交稿前核对原话、动作次序、参考归属和结尾。只在有遗漏或冲突时继续修正，每轮按本次要求返回完整稿。无法确认的关系按宿主约定报告，不猜配。
