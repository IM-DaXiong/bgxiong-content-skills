---
name: h3-image-prompt-writing
description: "为 MiniMax H3-Image 整理文生图与参考图编辑提示词，使用有序 Picture 引用、稳定 Subject 定义和明确的保留关系，保留用户事实与画内文字。供图片工作台优化提示词使用。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.1.0"
  bgx-categories: "visual-style"
  bgx-hosts: "optimize-image-prompt"
  bgx-display-name: "优化 H3-Image 生图提示词"
---

# 优化 H3-Image 生图提示词

忠实度由本入口已发送的规则负责。依据官方提交 40850901ab938303b5274122b5f305ebc5b75c80 的文生图和编辑指南做项目适配，不复制原文。旧提交 6ea7b9e 曾把中文相邻空格换成全角；本基线保留用户输入的原空格。半角、原有全角和无空格三种招牌文字都按引号内的实际字符保留。

## 文生图

用连贯英文写静态画面，用户指定的输出语言优先。画内字面文字加引号，保留拼写、标点和空格，并写明位置。只写目标画面。简短构想可以在授权范围内补视觉细节；身份和已有素材的事实必须有来源。

## 参考编辑

按输入顺序写 <Picture 1>、<Picture 2>。成稿是一段连续纯文本，依次写来源、目标关系、变化细节。完整保留的主体用独立关系句，例如 <Subject N> is fully preserved. 已定义文字范围内每条清晰可读内容按阅读顺序转写。同一身份的多图逐张写明。局部编辑要能看出改动对象和保留区域。

Picture 编号来自本次素材。缺图或未评审时按合同标明，不假装完成。
