---
name: minimal-product-reel
description: "竖屏产品探店短片：9:16 竖屏友好，前 2 秒视觉钩子，聚焦质感特写与使用场景，适用于产品展示与门店推广。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.3"
  bgx-min-program-version: "1"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "竖屏产品探店短片"
  bgx-purpose: "minimal-product-reel"
  bgx-protocol-range: "editing-skill/v1"
---

# 竖屏产品探店短片

## 核心原则
- 默认 9:16 竖屏构图，可使用操作 `manduo_suggest_reframe` 获取横片安全中心偏移。
- 前 2 秒展示最具吸引力的成品/细节特写，穿插使用动作与环境氛围。
- 节奏轻快干净，尽量少用花哨转场。

## 字幕与配乐
标题只点明已核实的卖点，避开产品与平台底部遮挡区。让干净的节拍配合产品动作。

## 智能体执行步骤

需要漫朵程序合同 v1。先用 `manduo_describe` 传 `{"view":"version"}` 取得当前 `catalogRev`，用 `manduo_find` 查可见操作，再以 `{"view":"schema","ids":["manduo_get_skill"]}` 查入参。缺少能力时停止并提示更新，不改用旧入口。

下文的操作名只填在 `steps[].op`，业务参数填在 `args`。纯读用 `manduo_read`，会修改内容、准备预演或写文件的程序用 `manduo_run`。先用 `manduo_check` 核对整个程序。每个新意图单独生成 `programId`，仅同一程序重试沿用原标识。检查结果不能当作完成回执，遇到 `pending` 或 `unknown` 先查原记录，不重复提交。

下面的 `manduo_read` 示例按实际目标替换秒数、目录修订和读取标识。

```json
{"programVersion":1,"catalogRev":"当前目录修订","programId":"本次读取标识","steps":[{"id":"style","op":"manduo_get_skill","args":{"skillId":"minimal-product-reel","targetDurationSec":60}}],"return":{"$ref":"style#"}}
```

1. 使用操作 `manduo_get_skill`，传入 `skillId="minimal-product-reel"` 和目标秒数 `targetDurationSec`，按返回的 `durationPreset` 估算镜数与镜长。用户指定的取舍优先，素材不足时保留有效内容，避免重复凑时长。
2. 在 `manduo_triage_folder` 和 `manduo_read_source_frames` 传同一 `skillId`。优先选择主体在竖屏安全区内的特写和使用动作。复查动作开头、中间与结尾，产品出框时换镜或调整构图。
3. 使用操作 `manduo_plan_decisions` 时写入 `decisionsDoc.skillId` 和 `decisionsDoc.planTargetSeconds`，预览后再提交。未选择风格时省略风格字段，不套用本包规则。
4. 有合适且获准使用的配乐时，按 `musicMood` 选曲，使用操作 `manduo_attach_music` 并传 `skillId`。有对白时用真实对白轨 ID 填写 `duckDialogueTrackId`，无配乐时保留原声。使用 `manduo_patch_captions` 时同样传入 `skillId`，无对白时不虚构台词。
5. 修改后重新预览，用 `manduo_quality_check` 检查时间线和音画，再用 `manduo_verify_delivery` 复核实际导出文件。
