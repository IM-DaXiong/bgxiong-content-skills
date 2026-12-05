---
name: story-trailer-roughcut
description: "为 MontaDuo 故事预告/片头做可视化粗剪：用只读候选 SQL 从稳定素材投影里挑选镜头，按目标时长与容差排序；叙事规则与模型指令写在正文，工程写入走 MontaDuo 编辑合同。离线可用上次有效包。"
metadata:
  bgx-max-model-requests: "8"
  bgx-workflow: clips-v1
  version: "0.1.0"
  bgx-categories: "postproduction"
  bgx-hosts: montaduo-roughcut
  bgx-display-name: "故事预告可视化粗剪"
  bgx-purpose: "story-trailer-roughcut"
  bgx-protocol-range: "roughcut/v1"
---

# 故事预告可视化粗剪

## 用途

在独立只读候选投影上选出预告片镜头，目标时长默认约 30 秒。SQL 只负责筛选与排序；剪辑叙事、看片指令与证据要求写在本文件。

## 包参数（见 resources/defaults.json）

- targetDurationSec / durationToleranceSec
- candidatesPerNode / preferredShotSec
- music：情绪、对白留白

## 候选投影合同

输入表 `candidates` 至少含：`candidate_id`（稳定）、`source_node_id`、`asset_version_id`、`is_current`、`available`、`duration_sec`、`description`、`tags_json`。  
输出：`candidate_id` 与确定性 `rank`；平分时按 `candidate_id` 字典序。

只运行 `resources/select-candidates.sql` 这一条绑定参数的 SELECT；宿主须隔离表/函数并设行数与耗时上限。

## 执行要点

1. 只使用 `available=1` 且 `is_current=1` 的候选，除非 defaults 允许历史版。
2. 粗选后再加密采样与对白句尾核验（见 T07 看片合同）。
3. 包 `version` 与摘要随 RoughCut run 冻结；执行中切换包只影响未来任务。
