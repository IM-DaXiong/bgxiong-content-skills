# 视频按人精修

在比格熊启用本技能后，可以向能查看画面的智能体说“精修第 3 集第 2 段开场左侧穿黑衣女子的小脸。她走到右边后继续跟她，保留其他人和原声，审片通过再采用”。自由画布也可以直接指定视频节点。

智能体根据开场全景和面部确认目标，检查交错、遮挡和重新出现的时段。精修结果先保存为候选。智能体对照原片与候选的全景、脸部特写和接缝，报告实际查看的时段。只有审片通过且原片仍是当前版本时才切换。中途换版、没有改善或看不清目标时，保留原选择。

需要比格熊已开放「智能体视频编辑」用途、已安装支持分段追踪的精修操作，并允许当前连接读取画面、提交任务和切换版本。通过 Creator MCP 或 CLI 调用时，智能体必须实际收到图片。旧版缺少所需能力时会停在对应步骤。此技能增强远景小脸的清晰度，不改变脸型、身份或动作。实际视频对照样例待制作。

[下载 1.0.0 安装包](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/video-person-edit-1.0.0.zip) · [GitHub Release](https://github.com/IM-DaXiong/bgxiong-content-skills/releases/tag/video-person-edit-1.0.0) · [查看 1.0.0 源文件](../../skills/video-person-edit/SKILL.md)
