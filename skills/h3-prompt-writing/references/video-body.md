H3 最终 body 的每一段描述必须用英文，包括主体定义、摘要、镜头、动作、环境、声音和配乐。即使原稿、身份锁和母版为中文，也要保留事实并翻译描述。仅对白、旁白、歌词和画内文字逐字保留原语种。保留引用编号、时间、否定和专名指代。按本次模式在 body 内写全片共用的一组章节，章节头一律用小写键名加冒号（如 `subject_definitions:`），**不要用 `[subject_definitions]` 方括号标题，也不要写 `S1 =` 或 `(S1)`**。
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
[Shot 1] <Subject 1> turns and says: <d>[Chinese] 走！</d>
overall_soundscape:
...
non_diegetic_music:
...
保留度标签：图像或视频用 `fully_preserved`、`partially_preserved`、`attribute_transfer`、`weak_reference`；音频用 `fully_copy`、`partially_copy`、`reference`、`weak_reference`。音色只借声音，不复制词句与信号；原轨复用按原轨口型同步，不重复发声。
`[Shot 1]` 不加时间码，保留动作时间窗与小数秒；仅实际切镜才新开 `[Shot N] At MM:SS.mmm`。凡能听见的说话内容（含电话声、画外音、旁白）都必须内联写成 `<d>[语种] 原话</d>`；无主体编号的画外声用声源描述，如 `an unseen man over the telephone says: <d>[Chinese] 原话</d>`，不编造编号也不省略标签。`overall_soundscape:` 逐项列出环境声与动作声（排除台词）；`non_diegetic_music:` 按指定音乐填写，明确无配乐写 `N/A`，未提及写`unspecified`。
交稿前逐段检查 body 和本次要求的 expression 文本。只有标题是英文、正文仍是中文时不合格。跳过原话、歌词和画内文字，把剩余中文描述全部译成英文后再返回，不能用中文母版覆盖英文成稿。示例只演示格式，不添加示例动作或对白。
