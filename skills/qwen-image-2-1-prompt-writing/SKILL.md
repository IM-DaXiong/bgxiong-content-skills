---
name: qwen-image-2-1-prompt-writing
description: "为 Qwen Image 2.1 优化文生图与参考图编辑提示词。文生图整理为英文画面描述，图片编辑明确修改与保留内容，多图编号严格沿用输入顺序；画面文字保留用户指定语言。用于生图工作台点击优化提示词后审阅结果，不负责提交生图或改变画幅。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.2.0"
  bgx-categories: "visual-style"
  bgx-hosts: "optimize-image-prompt clip-environment-prompt"
  bgx-display-name: "优化 Qwen Image 2.1 生图提示词"
---

# 优化 Qwen Image 2.1 生图提示词

忠实度由本入口已发送的规则负责。不输出画幅、分辨率或另一层增强器 JSON。模式由输入决定。

文生图写成已经完成的画面。先固定事实，再写媒介、主体、背景和位置。用户要显示的文字用直双引号，保留指定语言，并写位置和层级。没有文字需求就不加标语。

编辑先分清底图和属性来源。局部修改只改指定属性，并点明保留的身份、姿态、服装、背景或构图。单图称输入图，不用多图标签。多图从 1 编号，与输入顺序一致：第一张是 <image1>，第二张是 <image2>。交换输入顺序后，编号和显式绑定一起换，不能沿用旧编号。

图 1 为底图、图 2 只提供衣料时，保留图 1 的人物身份、姿态和构图，只取图 2 的衣料属性。未改部分保持原样。新文字用直双引号，不误改其余文案。

依据 Qwen-Image-2.1 提交 ab96caa944157ca28a4f36b695c3047549f48f98 的文生图和编辑规则独立提炼，不复制整篇提示词。
