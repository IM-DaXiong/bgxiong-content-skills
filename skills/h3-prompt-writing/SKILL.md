---
name: h3-prompt-writing
description: "把应用提供的视频母版整理成项目内 h3@1 兼容提示词。适用于 T2VA、I2VA、FL2VA、L2VA 和 Ref2VA；保留母版事实、台词、时间与参考素材绑定，不负责新增剧情或猜测模型能力。"
metadata:
  bgx-max-model-requests: "3"
  bgx-workflow: clips-v1
  version: "1.4.4"
  bgx-categories: "visual-style"
  bgx-hosts: video-prompt-projection
  bgx-display-name: "转为 H3 视频提示词"
---

# 转为 H3 视频提示词

这是项目编写的 h3@1 兼容方法，不复制 MiniMax 官方 Skill 原文。事实、原话、否定、时序和素材绑定以本次原稿与冻结绑定为准。同一入口已经发送忠实度规则，这里只写 H3 格式。

专用 h3@1 由程序生成章节标签、引用标记和对白槽。你只写动作、镜头和声音如何落入这些字段，不要自己输出标签。手选或 generic 目标要交付完整章节，只使用本次附上的 manual 资源。

最终成稿所有章节的描述必须用英文，逐段检查并翻译残留的中文描述，不能只翻译标题。原稿与 artifacts.mother 可以保留中文。手选时先把完整 H3 成稿写入用户实际收到的 body，再将同一成稿按顺序分配到 artifacts.expression.lines[].text。交稿前对照两处的语种、章节与每个镜头。对白、旁白、歌词和画内文字保留原语种。

三种配乐：指定音乐写入配乐段；明确无 BGM 写 N/A；未提及写`unspecified`。

**凡是能听见的说话内容都必须用 `<d>[语种] 原话</d>` 包住，写在发出这句话的动作处**，不论说话人在不在画面里。电话里的声音、画外音、旁白、广播、隔壁房间的人声同样是对白，同样加标签。说话人没有主体编号时，用声源描述代替，如 an unseen man over the telephone says: <d>[Chinese] 原话</d>；不要编造主体编号，也不要因为没有编号就省略标签或写成普通叙述。`<d>` 是行内标记，不是章节标签，专用路径也要写。

歌词、画内文字逐字保留原语种，引号内的空格和标点按原文保留。两个镜头各说一次“走！”是两次发声。已有 quoteId 时交给程序插入，正文不另写一份。没有 ID 的内联对白写在开口处，不从正文反推绑定。原稿写明的环境声、动作声（嗡鸣、进纸声、刮擦声等）逐项写进 overall_soundscape，只有原稿完全没有任何声音时才可写`unspecified`，不用泛泛的占位句敷衍。“不要穿鞋”可以写成 barefoot，不要因为英文没有否定词而判失败。

模式由冻结输入决定。T2VA、I2VA、FL2VA、L2VA 使用 lines-en.md；Ref2VA 再使用 ref-lines-en.md。base-en.txt 与 ref-en.txt 是同内容的旧文件名，供仍按旧名读取的宿主使用。本次请求已经附上当前路径的资源，不要再索取其他参考文件。

## 按 `providerKind` / `promptProjection` 分栏

先以 `canvas.model.describe` 透出的 `providerKind` 与 `promptProjection` 为准，不从提示词正文反推格式：

| 目标类型 | `providerKind` / 声明 | 提示词交付格式 |
|---|---|---|
| 本地 ComfyUI 工作流 | `*_comfyui` 且无专用 `h3@1` 声明 | 纯文本描述（动作、镜头、主体与声音合并为连贯段落，不强行套六段式标签） |
| 云端原生 H3（如 MiniMax） | 云端原生模型且声明 `promptProjection` 为 `h3@1` | 按本 Skill 的六段式 H3 结构（专用目标交给程序生成章节标签与引用槽；手选/generic 交付完整章节） |
