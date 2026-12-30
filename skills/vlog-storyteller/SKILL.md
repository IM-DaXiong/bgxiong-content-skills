---
name: vlog-storyteller
description: "同期声故事 Vlog：保留强时序性、自然现场环境音与有趣对白，适用于旅行、探店与日常记录。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.2"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "同期声故事 Vlog"
  bgx-purpose: "vlog-storyteller"
  bgx-protocol-range: "editing-skill/v1"
---

# 同期声故事 Vlog

## 核心原则
- 按真实时间线推进“出发 → 过程 → 小插曲/互动 → 收获收尾”。
- 优先调用 `manduo_analyze_source_audio` 锁定有说话和笑声的段落，再按需局部转写提取自然对白。
- 优先使用干净硬切（J/L-cut 更佳），保留真实感与现场氛围。

## 字幕与配乐
用同期声串起故事，按语义断句。配乐在转场时接入，保留有意义的生活环境声。

## 智能体执行步骤

1. 调用 `manduo_get_skill`，传入 `skillId="vlog-storyteller"` 和目标秒数 `targetDurationSec`，按返回的 `durationPreset` 估算镜数与镜长。用户指定的取舍优先，素材不足时保留有效内容，避免重复凑时长。
2. 在 `manduo_triage_folder` 和 `manduo_read_source_frames` 传同一 `skillId`。用同期声锚定到达、经历和回望，优先选取不同地点的声音线索。复听过渡处，避免环境声突然中断。
3. 调用 `manduo_plan_decisions` 时写入 `decisionsDoc.skillId` 和 `decisionsDoc.planTargetSeconds`，预览后再提交。未选择风格时省略风格字段，不套用本包规则。
4. 有合适且获准使用的配乐时，按 `musicMood` 选曲，调用 `manduo_attach_music` 并传 `skillId`。有对白时用真实对白轨 ID 填写 `duckDialogueTrackId`，无配乐时保留原声。使用 `manduo_patch_captions` 时同样传入 `skillId`，无对白时不虚构台词。
5. 修改后重新预览，用 `manduo_quality_check` 检查时间线和音画，再用 `manduo_verify_delivery` 复核实际导出文件。
