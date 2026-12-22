H3 用英文描述动作、镜头、环境和声音；对白、歌词、旁白和画内文字保留原语言原字。按本次模式在 body 内写全片共用的一组章节，章节头一律用小写键名加冒号（如 `subject_definitions:`），**不要用 `[subject_definitions]` 方括号标题，也不要写 `S1 =` 或 `(S1)`**。
文生、首帧、首尾帧或仅尾帧按 `integrated_multimodal_description:`、`overall_soundscape:`、`non_diegetic_music:` 排列。严格帧只作起点或终点，不作为编号参考，不臆造帧中细节。
参考模式按以下六段模板排列（主体号 `<Subject N>` 与图片号 `<Picture N>` 相互独立，人物、道具、场景均可编号并各定义一次；一整套来自定妆照的服饰直接写 `overall look from <Picture N>`，不要逐项复述五官、衣物或陈设清单）：
subject_definitions:
<Subject 1>: the role, overall look from <Picture 2>.
<Subject 2>: the location from <Picture 1>.
summary:
[reference generation] concise event summary.
retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved
<Subject 2> (appears in [Shot 1]): fully_preserved
detailed_description:
[Shot 1] <Subject 1> ... says: <d>[Chinese] 走！</d>
overall_soundscape:
...
non_diegetic_music:
...
保留度标签：图像或视频用 `fully_preserved`、`partially_preserved`、`attribute_transfer`、`weak_reference`；音频用 `fully_copy`、`partially_copy`、`reference`、`weak_reference`。音色只借声音，不复制词句与信号；原轨复用按原轨口型同步，不重复发声。
`[Shot 1]` 不加时间码，保留动作时间窗与小数秒；仅实际切镜才新开 `[Shot N] At MM:SS.mmm`。凡能听见的说话内容（含电话声、画外音、旁白）都必须内联写成 `<d>[语种] 原话</d>`；无主体编号的画外声用声源描述，如 `an unseen man over the telephone says: <d>[Chinese] 原话</d>`，不编造编号也不省略标签。`overall_soundscape:` 逐项列出环境声与动作声（排除台词）；`non_diegetic_music:` 按指定音乐填写，明确无配乐写 `N/A`，未提及写“未指定”。
