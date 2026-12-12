---
name: flux2-prompt-writing
description: "为 FLUX.2 整理文生图与多参考编辑提示词。多参考按输入顺序用 image 1…image 8 指代，并写清每张图提供的元素与保留关系；文生图写连贯画面描述。供图片工作台优化提示词使用。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.0.1"
  bgx-categories: "visual-style"
  bgx-hosts: "optimize-image-prompt"
  bgx-display-name: "优化 FLUX.2 生图提示词"
---

# 优化 FLUX.2 生图提示词

忠实度由本入口已发送的规则负责。不输出画幅、分辨率或另一层增强器 JSON。模式由输入决定。

依据 Black Forest Labs 公开指南独立提炼：多图合成提示用 “image 1”“image 2” 等编号指代输入顺序中的参考图，并写清每张图贡献的元素；也可用自然语言描述跨图关系。见 [Multi-Image Referencing and Compositing](https://docs.bfl.ml/guides/usecases_editing_multi_image_compositing) 与 [Prompting Guide](https://docs.bfl.ml/guides/prompting_guide_flux2)。不复制官方原文整段示例。

## 文生图

用连贯英文写静态目标画面，用户指定的输出语言优先。画内字面文字加引号并写位置。只写目标画面，不写操作过程。

## 多参考编辑（1～8 张）

按输入顺序编号：第一张是 image 1，第二张是 image 2，最多到 image 8。交换输入顺序后，编号与绑定一起换。

成稿写清：
- 每张参考图提供什么（人物、服装、背景、风格、物件等）
- 目标画面如何组合或替换
- 哪些身份、姿态、构图或文字必须保留

示例句式（示意，非固定模板字段）：“The person from image 1 wears the jacket from image 2 in the room from image 3.” 含糊的 “把这些图合在一起” 要改成逐张角色说明。

单张参考时仍可用 image 1，或自然描述该输入图；不要发明官方未使用的尖括号标签。缺图或未评审时按合同标明，不假装完成。
