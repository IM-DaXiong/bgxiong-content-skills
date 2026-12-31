---
name: video-person-edit
description: "用户要在已有片段或画布视频中按位置、衣着和动作指定一个人，跟踪精修远景小脸并审片时使用。核对人物换位、遮挡和接缝，只采用有证据通过的候选。"
metadata:
  bgx-workflow: clips-v1
  version: "1.0.1"
  bgx-min-program-version: "1"
  bgx-categories: "postproduction"
  bgx-hosts: creator-video-edit
  bgx-display-name: "视频按人精修"
---

# 视频按人精修

“把开场左边穿黑衣服的女子的小脸精修一下”指增强画面中小脸的清晰度。保持脸型、身份、表情、动作、其他人、背景和原声。瘦脸、换人或只替换某个角色的动作另需对应的专用能力。本流程不改动作，不用换人、驱动表演、全片重绘或遮罩跟踪代替。

## 锁定一份原片

1. 需要比格熊程序合同 v1。在当前连接用 `creator_describe` 传 `{"view":"version"}` 取得 `catalogRev`，用 `creator_find` 查可见操作，再用 `creator_describe` 传 `{"view":"schema","ids":["resource.get"]}` 分批核对各操作与入参，查看权限和 `video.edit.capabilities.list`。必须有支持 `media-target-range-repair-v1` 的精修操作、实际可见图片、精确版本读回、`reviewSource`、轨迹分页、审片检查点和选版的 `reviewGuard`。旧宿主、缺权限或能力不齐就指出缺项并停下，禁止删字段重试、静默改用其他操作或增加费用。只在实际使用时按需提示缺失组件和大小，用户确认后才下载，取消就停。
2. 下述操作名填在 `steps[].op`，参数填在 `args`。用 `creator_check` 预检，已确认的纯读用 `creator_read`，准备、提交、轮询可能写回的任务和采用操作用 `creator_run`。F1 使用宿主绑定的本轮请求和权限，禁止自填请求身份。外部调用沿用本轮 `requestRef`，缺失时单独运行 `request.open`，按真实回执给后续程序的顶层 `callContext.requestRef` 赋值。用 `clip.workflow.read` 的剧集目录和 `clipSelectors[].playPosition` 定位第几段，区别标题编号。自由画布用 `node.search`、`canvas.workbench.read` 定位项目和节点。只认已授权的确切视频版本，明确指定历史版时锁定历史版。同名、多个匹配、草稿冲突时先查上下文消歧，仍不唯一就停，不选第一项。
3. `resource.get` 每次只取一版。下例为外部 `creator_read` 的入参，F1 省略 `requestRef`。替换为实际目录修订、读取标识、真实引用和时间，保留完整图片附件。自由画布将 owner 换成含 `kind:"canvasNode"`、`projectId`、`nodeId` 的对象。

```json
{"programVersion":1,"catalogRev":"当前目录修订","programId":"本次读取标识","callContext":{"requestRef":"r","includeImageContent":true},"steps":[{"id":"source","op":"resource.get","args":{"refs":[{"kind":"mediaVersion","owner":{"kind":"clipNode","workspaceId":"w","nodeId":"n"},"versionId":"v"}],"videoReview":{"timestampsMs":[400,1200,2000]}}}],"return":{"$ref":"source#"}}
```

4. 从 `items[0].content` 核对 `activeVersionId`、`draftDigest`、`contentDigest`、`mediaRef`、`sourceProof` 和 `output`。无凭据、媒体无法解码或内容已变就停。按原片绝对毫秒分批取图，每页最多六点。检查 `output.frames` 的 `status=preview`、`imageIndex` 对应图片、`decoded.frame` 和 `offsetUs`。只有路径、数字或摘要均算未看。缺图可缩小单页重取。

## 选人并沿轨迹核对

1. 固定 `submission` 的 `schemaVersion=1`、`capability` 五项现场值、`source`、`inputs`、提示词、`params`、`output`、`writeBack`。按当前声明和用户已保存选择保留参数与引用顺序。源用 `media={kind:"hostMedia",mediaRef}`，范围 `[rangeStartMs,rangeEndMs)`。匹配宽高、帧率，保留原声。回写同节点，片段用 `hostKind=clipCanvas`、`projectId=workspaceId`，自由画布用 `freeCanvas` 和项目 ID。`writeBack.targetId` 填节点 ID。各步都携带 `writeBack.reviewSource={ref,sourceProof}`，ref 为刚读的完整原片引用。
2. 在校正方向和像素宽高比后的全景找到开场左侧黑衣女子，核实衣领、肩线和面部归属。找清楚帧，调用 `video.edit.seed`，传 submission、原片绝对微秒 `timeUs` 和人物 `targetId`。同一请求续办同一人沿用该 ID，换人、换源或另开任务就新建。用同一 ref 再调 `resource.get`，将 `videoReview` 换成 `{"seedTaskId":"选脸回执的任务号"}`，与 `timestampsMs` 互斥。看干净全景、`markedImageIndex` 标记图和 `decoded.markers`。核对 receipt 的宽高、图像摘要及 `frame` 的 pts、timeBaseNumerator、timeBaseDenominator、ordinal、timeUs。多人交错时沿相邻帧跟人，换到右侧仍跟原人。无法确认时换清楚帧，绝不按最左、最大或第一个候选猜。
3. `video.edit.trajectory` 传同一 submission 和 action。首轮 `action.action=initial`，带该人物 targetId、新 UUID requestId 和 `anchor={seedTaskId,anchor:{frame,imageDigest,box,candidateId}}`。内层原样复制同帧回执及所选候选的归一化框。initial 已应用首版，不再 apply。已有轨迹用 recover 和 targetId 恢复，核对来源、人物及修订。
4. 按 `binding` 与 `revision` 查阅每页。只要有 `nextCursor` 就以 `action={action:"status",binding,cursor:nextCursor}` 续读，试算页也要读完。按 range、runs、frameTimesUs、sourceSize、overlays 复看 present、lost、skip 的实际画面。换镜、交错、遮挡和重新出现时加看前后帧。框仅供定位。用选区帧表索引，不用固定帧率推算或把页内下标当全段索引。
5. 错跟时在该段重新选脸。patch 带当前 binding、parent、全新 UUID requestId、半开索引范围 `[startFrame,endFrame)` 和段内 anchor。仅确认人物不可见或明确要求跳过才传显式 `anchor:null`。检查 trial、接缝和段外画面。合格用原样 pending 与 binding 执行 apply，否则 discard。更新后复核全段。仍有疑点、未处理的丢失、待定试算或没有可修目标就停止提交。

## 生成候选并审片

1. 仅在授权范围内调用 `video.edit.submit`。在 submission 中加入已确认的 `trajectoryFreeze={kind:"trajectoryFreeze",binding,revision}`，不混用其他选人字段。保存 taskId，用 `video.edit.task.get` 跟进原任务，必要时用 `video.edit.status.read` 复核。只有原任务 `state=succeeded` 且返回 `resultVersionRef` 才按该确切版本取候选。核对 `version.generativeVideoEdit` 的来源、选区、任务及轨迹。
2. 比较拼回原片的完整候选。原版和候选分别用相同 `timestampsMs` 取图。选区三等分，取各段中点，至少三对全景。另取至少一对清晰目标脸部特写，双方用相同时间和相同 `videoReview.crop`。crop 的 x、y、width、height 按完整显示画面归一化，框须在画内。核对实际解码时间同段且两帧相差不超过 100 毫秒，动作不同步就补看。短片不足三段有效证据时保留候选。
3. 每个镜头补看目标可见的起中末，以及运动、遮挡、换位、重跟、选区边界和前后相邻帧。检查多人和背景是否误改、脸部清晰度是否提升、身份、脸型、口型、表情、抖动、边缘和接缝。检查画幅、旋转、时长和声轨。音画同步只报告实际核验的部分。未收到图、未覆盖风险段或无法比较判 incomplete。无改善、旁人误改或其他质量问题判 fail。只对证据齐全且改善明确的结果判 pass。
4. `request.checkpoint` 按当前 schema 保留 schemaVersion、intentDisposition、goals、decisions，另传 `videoReview`。以下只示意该字段，替换成原片凭据、实际任务、候选版本和每对原片 before、候选 after 的帧级 `evidenceRef`，补齐所有实际观察及结论。

```json
{"sourceProof":"原片凭据","taskId":"生成任务","versionId":"候选版本","comparisons":[{"before":"起原","after":"起候"},{"before":"中原","after":"中候"},{"before":"末原","after":"末候"},{"before":"局部原","after":"局部候"}],"verdict":"pass","summary":"逐项写明已看时间、改善、保留项和未核范围"}
```

5. 只有 pass、有本次返回的 `reviewRef` 且当前仍是原版才自动采用。把 `reviewGuard={sourceProof,expectedActiveVersionId,taskId,reviewRef}` 与候选 versionId 一起传给选版动作，预期当前版填原版 ID。片段用 `clip.workflow.change.prepare` 的 `clip.graph.change` 内 `mediaVersionSet`，自由画布用 `canvas.change.prepare` 的 `mediaVersion.set`。执行 `change.apply` 后回读当前版、媒体、原片和草稿。未通过、未核完、历史版与当前版不一致或中途发生冲突均保留原选择和候选，禁止改用普通选版。区分候选已生成与已采用，报告已看时间、问题段及未核项，不把抽样称为逐帧审查。

## 断线与取消

每个新意图使用唯一 `programId`，仅原样重试沿用原标识。分别保存程序与步骤标识和小型回执，先记录再提交，不记录原始脸图、特征或密钥。断线用 `request.get`、`request.resume` 查原请求，按原 taskId 或 submission 查状态，采用结果未知查 `change.status`。已受理或受理未知都不重复提交。`waiting_confirmation` 仅查原单，有原受理证据才带最新 expectedRevision 调 `video.edit.reconcile`。收到取消就停止新操作，按现有权限取消原请求及可取消任务并核实终态。补看与局部纠错须有新依据，预算不足、失权或无进展就停。需要重修时从原片开始，重新审片。
