---
name: seedream-5-5-prompt-writing
description: "为豆包 Seedream 5.5 优化文生图、单图编辑和多参考图合成提示词。沿用用户语言和素材顺序，明确改动范围、保留项、画内文字与透明区域。供图片工作台的优化助手使用。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.0.4"
  bgx-categories: "visual-style"
  bgx-hosts: "optimize-image-prompt"
  bgx-display-name: "优化 Seedream 5.5 生图提示词"
---

# 优化 Seedream 5.5 生图提示词

沿用用户语言。只写提示词，不改画幅、分辨率或提交生图。

文生图先写主体、数量、动作和场景，再按需要补景别、位置、光线和材质。画内文字加引号并逐字保留。

局部编辑用「只将什么位置的什么对象改成什么」。例如只把左侧灯罩改成绿色，灯架、邻近物体和影子按用户要求保留。其余区域保持原样。

多图合成按素材栏顺序称图1、图2，逐张说明提供的属性、目标位置和保留范围。用户指定的底图标明编号。

只有用户或任务要求透明背景时，写保留的主体、透明区域和半透明边缘。不画底色或棋盘格。透明能否输出取决于工作台选项。
