---
name: generic-video-prompt-writing
description: "冻结目标为 generic@1 时，将片段视频内容整理为中立自然语言，保留来源、时序与逐字原话；不替代损坏或缺失的专属格式绑定。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.1.4"
  bgx-categories: "visual-style"
  bgx-hosts: "video-prompt-projection"
  bgx-display-name: "转为通用视频提示词"
---

# 转为通用视频提示词

仅在冻结目标为 generic@1 时使用。专属档案损坏或未注册时交回应用，不用本包替代。

用正文语言写连贯自然语言。保留主体、动作、时序、否定和原话。参考用自然语言说明用途，不手写厂商 token 或机器时间码。用户已有的时间和画面文字完整保留。没有参考就不虚构参考。显式绑定的素材按编号和用途保留，不猜测首尾。表达行若被要求，只关联给定的事实和引用，不另造字段。
