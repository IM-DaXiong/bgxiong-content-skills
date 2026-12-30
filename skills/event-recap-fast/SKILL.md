---
name: event-recap-fast
description: "活动发布会快剪：强节奏 BPM 卡点、捕捉掌声欢呼峰值与舞台高潮，适用于发布会、展会、赛事与年会。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.2"
  bgx-categories: "postproduction"
  bgx-hosts: manduo-roughcut
  bgx-display-name: "活动发布会快剪"
  bgx-purpose: "event-recap-fast"
  bgx-protocol-range: "editing-skill/v1"
---

# 活动发布会快剪

## 核心原则
- 开场 2 秒必须用最具冲击力的全景或核心画面抓眼球。
- 使用 `includeBeats: true` 检测配乐 BPM 与拍点，镜长控制在 0.8–2.0 秒。
- 长录音/长录像优先通过音频能量窗定位掌声、欢呼与主讲高光段。

## 字幕与配乐
用简短场次标题标记舞台高潮。字幕避开演示屏幕，音乐选强节拍，在掌声处降音量。

## 智能体执行步骤

1. 调用 `manduo_get_skill`，传入 `skillId="event-recap-fast"` 和目标秒数 `targetDurationSec`，按返回的 `durationPreset` 估算镜数与镜长。用户指定的取舍优先，素材不足时保留有效内容，避免重复凑时长。
2. 在 `manduo_triage_folder` 和 `manduo_read_source_frames` 传同一 `skillId`。比较掌声、欢呼与台上动作，剔除话筒碰撞产生的假峰值。音乐节拍不可靠时按动作切，不截断发言。
3. 调用 `manduo_plan_decisions` 时写入 `decisionsDoc.skillId` 和 `decisionsDoc.planTargetSeconds`，预览后再提交。未选择风格时省略风格字段，不套用本包规则。
4. 有合适且获准使用的配乐时，按 `musicMood` 选曲，调用 `manduo_attach_music` 并传 `skillId`。有对白时用真实对白轨 ID 填写 `duckDialogueTrackId`，无配乐时保留原声。使用 `manduo_patch_captions` 时同样传入 `skillId`，无对白时不虚构台词。
5. 修改后重新预览，用 `manduo_quality_check` 检查时间线和音画，再用 `manduo_verify_delivery` 复核实际导出文件。
