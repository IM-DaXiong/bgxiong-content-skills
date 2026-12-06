---
name: kling-prompt-writing
description: "依据冻结的 Kling Classic 或 Omni 目标，将片段视频稿表达为当前模式所需内容，保留真实引用与原话；经典版和 Omni 的资源与能力不混用。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.2.0"
  bgx-categories: "visual-style"
  bgx-hosts: "video-prompt-projection"
  bgx-display-name: "转为可灵视频提示词"
---

# 转为可灵视频提示词

忠实度与原话由本入口已发送的规则负责。经典版只读 classic.md，Omni 只读 omni.md，两份不能拼在同一次请求里。没有明确绑定时说明缺口，不猜型号。

动作、运镜和物理轨迹按母版写。多镜头与 multi_shot 是否联动以本次快照为准，不要自行打开未声明的参数。编辑或延长已有成片时写改什么、留什么或接续什么，不伪装成多图参考。

建议把最终提示词字段写在 2,500 个字符以内。2,600 和 3,072 仍在该字段上限内，3,073 超出 3,072 的字段边界。建议值只指导写作，不作为程序拒收条件。
