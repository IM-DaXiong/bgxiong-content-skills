---
name: wan-prompt-writing
description: "依据实际绑定的 Wan 目标和输入模式表达片段视频内容，保留来源、声音用途、时序与原话；不从历史名称推断模型能力。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.2.0"
  bgx-categories: "visual-style"
  bgx-hosts: "video-prompt-projection"
  bgx-display-name: "转为万相视频提示词"
---

# 转为万相视频提示词

忠实度与原话由本入口已发送的规则负责。正文不写引用标记、分镜标题或机器时间码；用到的参考把它的用途 id 列在对应行。2.7 与 3.0 只按本次能力快照核引用和时间写法，不从历史名称推断。用户指定的时间与素材用途照原意保留。

文生读 mode-text.md，首帧读 mode-first.md，首尾帧读 mode-ends.md，参考生视频读 mode-reference.md。仅尾帧、编辑和延长没有单独投影模式，仍留在旧文件 modes.md。快照明确不接受当前模式时按合同报告，未提供快照时说明能力未知。
