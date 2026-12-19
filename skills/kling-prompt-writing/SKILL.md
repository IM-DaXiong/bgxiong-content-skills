---
name: kling-prompt-writing
description: "按可灵 Classic 或 Omni 的当前模式整理动作、运镜、关键帧与声音，保留原话和明确的素材用途。"
metadata:
  bgx-max-model-requests: "3"
  bgx-expansion: preserve
  bgx-workflow: clips-v1
  version: "1.5.0"
  bgx-categories: "visual-style"
  bgx-display-name: "转为可灵视频提示词"
  bgx-hosts: "video-prompt-projection"
---

# 转为可灵视频提示词

## 动作和镜头

清楚的原句沿用，只调整必要的表达，不扩写、不加字幕。文生先写主体动作，再写已有环境和镜头。首帧写接下来的变化，有序关键帧写相邻状态如何过渡，停在目标末态，不加回弹。连续镜头不拆，多镜头保留切点与时长，不自行开启 multi_shot。对白逐字保留，音色与原轨分开。

## 参考和编辑

Classic 只用获准帧位，Omni 分清主体、风格、动作参考与待编辑视频。编辑写改动和保留项，延长从末态接续。若附 classic.md 或 omni.md，只用匹配的一份。未知型号只按明确用途写。逐行保留原 referenceUseIds。正文 body 和对应的 artifacts.expression.lines[].text 同时写明每个已绑定对象、用途和实际标签，不只写“与参考图一致”。

## 图片引用

手选可灵多图或 Omni 参考时默认用 4.0 写法。按实际提交的图片从 1 编号：首帧（如有）、按 ordinalWithinKind 排列的参考图、尾帧（如有）。视频和音频不占图片号，勿按出场顺序或用途 ID 编号。例如无首帧时“大熊（五官与外貌参考 @image_1）走进 @image_2 所示房间”；增加首帧后两图改用 @image_2、@image_3。示例按真实绑定替换，不照搬。多人共图、一人多图分别保持。Classic 和纯关键帧不套多图标签。明确为 O1 旧接口时用 <<<image_1>>> 等；明确给出的目标别名和语法优先。自查两处标签与绑定逐一对应，缺图或绑定不明不猜号。

旧示例按 2,500 字符规划。仅当本次字段上限为 3,072 时，3,073 才超出该界限。按实际声明判断，不因建议值删减原话。

交稿前核对原话、动作次序、参考归属和结尾。只在有遗漏或冲突时继续修正，每轮按本次要求返回完整稿。无法确认的关系按宿主约定报告，不猜配。
