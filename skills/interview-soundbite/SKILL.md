---
name: interview-soundbite
description: "访谈口播金句：文字驱动剪辑，先转写定位金句与观点，再用 B-roll 遮切口，适用于访谈、播客切片与知识口播。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.3"
  bgx-min-program-version: "1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "访谈口播金句"
  bgx-purpose: "interview-soundbite"
  bgx-protocol-range: "editing-skill/v1"
---

# 访谈口播金句

## 核心原则
- **文字优先**：先用 `manduo_analyze_source_audio` 锁定说话段，再调用 Any2Text 局部转写提取完整金句。
- 去掉过长静音与无意义停顿，但保持句意连贯，切口处可叠 B-roll 画面过渡。
- 背景配乐压低 16 dB 以上，确保人声清晰可辨。

## 字幕与配乐
按原话断句并校对人名，字幕避开人物下巴。用低密度伴奏，保留呼吸和句间停顿。

## 智能体执行步骤

需要漫朵程序合同 v1。先用 `manduo_describe` 传 `{"view":"version"}` 取得当前 `catalogRev`，用 `manduo_find` 查可见操作，再以 `{"view":"schema","ids":["manduo_get_skill"]}` 查入参。缺少能力时停止并提示更新，不改用旧入口。

下文的操作名只填在 `steps[].op`，业务参数填在 `args`。纯读用 `manduo_read`，会修改内容、准备预演或写文件的程序用 `manduo_run`。先用 `manduo_check` 核对整个程序。每个新意图单独生成 `programId`，仅同一程序重试沿用原标识。检查结果不能当作完成回执，遇到 `pending` 或 `unknown` 先查原记录，不重复提交。

下面的 `manduo_read` 示例按实际目标替换秒数、目录修订和读取标识。

```json
{"programVersion":1,"catalogRev":"当前目录修订","programId":"本次读取标识","steps":[{"id":"style","op":"manduo_get_skill","args":{"skillId":"interview-soundbite","targetDurationSec":60}}],"return":{"$ref":"style#"}}
```

1. 使用操作 `manduo_get_skill`，传入 `skillId="interview-soundbite"` 和目标秒数 `targetDurationSec`，按返回的 `durationPreset` 估算镜数与镜长。用户指定的取舍优先，素材不足时保留有效内容，避免重复凑时长。
2. 在 `manduo_triage_folder` 和 `manduo_read_source_frames` 传同一 `skillId`。先听完整问答再挑能独立成立的句子，保留否定词和限定条件。用相关画面覆盖切点，合成后复听语义与口型。
3. 使用操作 `manduo_plan_decisions` 时写入 `decisionsDoc.skillId` 和 `decisionsDoc.planTargetSeconds`，预览后再提交。未选择风格时省略风格字段，不套用本包规则。
4. 有合适且获准使用的配乐时，按 `musicMood` 选曲，使用操作 `manduo_attach_music` 并传 `skillId`。有对白时用真实对白轨 ID 填写 `duckDialogueTrackId`，无配乐时保留原声。使用 `manduo_patch_captions` 时同样传入 `skillId`，无对白时不虚构台词。
5. 修改后重新预览，用 `manduo_quality_check` 检查时间线和音画，再用 `manduo_verify_delivery` 复核实际导出文件。
