---
name: highlight-cinematic
description: "通用质感高光快剪：适用于婚礼预告、旅行集锦、活动回顾，强调起承转合、高帧率升格慢放与关键原声金句。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.3"
  bgx-min-program-version: "1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "质感高光快剪"
  bgx-purpose: "highlight-cinematic"
  bgx-protocol-range: "editing-skill/v1"
---

# 质感高光快剪

## 叙事结构
1. 开场钩子：用环境建立或最具氛围感的动态画面快速定调。
2. 细节推进：穿插特写（物件、光影、手部动作、环境纹理）。
3. 情绪高潮：优先选用稳定推镜、人物互动或高帧率升格慢放镜头。
4. 温暖收尾：停在眼神、笑容、远景或有余韵的定格情绪上。

## 选镜与避坑
- 主动跳过工作人员闯镜、镜头遮挡、严重失焦、强眩光和剧烈甩镜。
- 对 10-bit Log 灰片使用 `previewLut: "auto_rec709"` 预览核对肤色与曝光。
- 若存在精彩对白/誓词/欢呼，保留 1–2 句短原声钩子并将配乐压低约 14 dB。

## 字幕与配乐
片名在留白处短暂出现。配乐从温暖铺陈过渡到情绪高潮，人物说话时压低配乐。

## 智能体执行步骤

需要漫朵程序合同 v1。先用 `manduo_describe` 传 `{"view":"version"}` 取得当前 `catalogRev`，用 `manduo_find` 查可见操作，再以 `{"view":"schema","ids":["manduo_get_skill"]}` 查入参。缺少能力时停止并提示更新，不改用旧入口。

下文的操作名只填在 `steps[].op`，业务参数填在 `args`。纯读用 `manduo_read`，会修改内容、准备预演或写文件的程序用 `manduo_run`。先用 `manduo_check` 核对整个程序。每个新意图单独生成 `programId`，仅同一程序重试沿用原标识。检查结果不能当作完成回执，遇到 `pending` 或 `unknown` 先查原记录，不重复提交。

下面的 `manduo_read` 示例按实际目标替换秒数、目录修订和读取标识。

```json
{"programVersion":1,"catalogRev":"当前目录修订","programId":"本次读取标识","steps":[{"id":"style","op":"manduo_get_skill","args":{"skillId":"highlight-cinematic","targetDurationSec":60}}],"return":{"$ref":"style#"}}
```

1. 使用操作 `manduo_get_skill`，传入 `skillId="highlight-cinematic"` 和目标秒数 `targetDurationSec`，按返回的 `durationPreset` 估算镜数与镜长。用户指定的取舍优先，素材不足时保留有效内容，避免重复凑时长。
2. 在 `manduo_triage_folder` 和 `manduo_read_source_frames` 传同一 `skillId`。从不同场景中选取清晰的运动段作为高潮，给关键表情留出停顿。先核对 Log 预览和源帧，再决定是否使用升格和叠化。
3. 使用操作 `manduo_plan_decisions` 时写入 `decisionsDoc.skillId` 和 `decisionsDoc.planTargetSeconds`，预览后再提交。未选择风格时省略风格字段，不套用本包规则。
4. 有合适且获准使用的配乐时，按 `musicMood` 选曲，使用操作 `manduo_attach_music` 并传 `skillId`。有对白时用真实对白轨 ID 填写 `duckDialogueTrackId`，无配乐时保留原声。使用 `manduo_patch_captions` 时同样传入 `skillId`，无对白时不虚构台词。
5. 修改后重新预览，用 `manduo_quality_check` 检查时间线和音画，再用 `manduo_verify_delivery` 复核实际导出文件。
