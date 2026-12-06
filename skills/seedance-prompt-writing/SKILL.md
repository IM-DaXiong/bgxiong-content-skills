---
name: seedance-prompt-writing
description: "把冻结的片段视频内容表达成 Seedance（2.0 系列）视频提示词的写法：主体定义与绑定、镜头时序、动作与运镜，以及文生、帧约束、多模态参考的差异。只改写表达，不新增、删改或重排母版事实。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.2.0"
  bgx-categories: "visual-style"
  bgx-hosts: video-prompt-projection
  bgx-display-name: "转为 Seedance 视频提示词"
---

# 转为 Seedance 视频提示词

忠实度、否定和原话由本入口已发送的规则负责。这里只写 Seedance 表达。引用标记、镜头标题、机器时间码和逐字台词包装由适配器编译。正文用母版称呼，不手写图片序号或花括号台词。

用户给出的秒窗、小数和切点照原意保留。单镜主要运镜和精确秒窗是写法建议，不是改写用户时间的理由。多图或多模态才附带声音规则。

当前模式只读一份资源：文生读 mode-text.md；首帧、首尾帧和仅尾帧读 mode-frame.md；多图与多模态参考读 mode-reference.md。编辑和延长没有单独的投影模式，仍写在旧文件 modes.md，仅旧宿主整文件读取时会见到。独立入口读 standalone.md，由你写出最终标记。

写法依据火山引擎 Seedance 2.0 指南的公开发布版本，经改写为只表达已定内容，不是官方原文。
