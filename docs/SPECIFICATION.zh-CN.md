# 标准技能包

当前可安装格式是目录或 ZIP，根上有 `SKILL.md`。需要附件时使用 `references/` 等相对路径。单文件只适合没有附件的方法。

`SKILL.md` 开头是 YAML frontmatter：

- `name`：与目录名相同，小写字母、数字和连字符。
- `description`：给人和目录看的用途说明。
- `metadata.bgx-hosts`：空格分隔的用途，必须来自宿主合同快照。
- `metadata.bgx-workflow`：当前执行写 `clips-v1`。这不是开放技能格式的必填项；缺少它时应用仍可导入，但当前执行不可用。
- `metadata.version`：自有发行包使用 `MAJOR.MINOR.PATCH`。
- `metadata.bgx-display-name`：可选的展示名。
- 提示词改写或优化用途在 `metadata.bgx-max-model-requests` 中声明正整数字符串，如 `"3"`。数量含首轮，宿主最多执行 10 次。可用 `metadata.bgx-min-model-requests` 声明最少轮数，同样写成带引号的正整数，不能大于本包上限，省略时为 1。内容方法决定轮数，只选格式方法时由格式方法决定。正文提供自评目的、标准和继续条件，并要求每轮给出完整成稿。

对依赖统一编程接口的官方方法，填写 `metadata.bgx-min-program-version`，当前值为带引号的 `"1"`。合同快照 `skillMetadataExtensions.program.requiredPackages` 列出必须声明的包。漫朵风格在 `profile.json` 同时声明数字 `minProgramVersion`，包名与版本保持一致。旧版允许查看和导出，执行前检查版本，缺失或不匹配时请用户手动更新，不自动下载。外部智能体先查询实际服务的合同和修订，方法中列出的业务操作名放入程序步骤。

## 优化窗口的快捷选项

可选键 `metadata.bgx-quick-options` 是用 YAML 引号包住的 JSON 数组，例如 `bgx-quick-options: '[{"label":"光线","choices":["晨光","暮光"]}]'`。每行有一个非空且唯一的名称，以及一组非空、互异的字符串选项。用户可以每行选一项，也可以全部留空。宿主按声明顺序把选中的“名称：选值”追加到本次优化的补充要求。切换方法、关闭窗口或提交后清空选择。

## 内容方法的容量与切分

内容方法可以说明多少秒能呈现多少内容，以及适合在哪里切开。例如在同一轮对话得到回应后切，或在双方站位稳定后切。用作者熟悉的白话描述，省略宿主的提醒阈值和协议字段名。这一节可选；未声明方法的部分由通用基准处理。

正文写创作方法和素材表达规则。机器读取的布局使用 `references/layout.json` 中宿主已支持的字段。适配器模型的时长、画幅、分辨率、素材槽和其他操作参数以当前包声明为准。需要给外部智能体配置已安装操作时，使用应用的公开工作台合同，见[宿主能力边界](HOST-CAPABILITIES.zh-CN.md)。

包摘要按应用合同 `bgx-agent-skill-digest-v1` 计算，包含包内全部普通文件。给用户看的长说明放在本仓库 `docs/skills/`，不要为了写说明去改已经发布的包字节。若说明必须放进包内，先提高 `metadata.version`，再重新计算摘要。

旧格式要求 `skill.manifest.json` 和 `local.*` 标识。那是本仓库的历史材料，不是新技能的默认写法。

## 视频优化单正文方法

支持单正文的宿主读取同一个格式包的 `references/video-body.md` 和 `references/video-cites.json`。前者只描述目标模式的差异，后者以 `schemaVersion: 1` 关联 `profile`、按媒体类型分组的 `templates` 和首尾帧是否占图片号的 `imageIncludesFrames`。模板只使用固定文字和一个 `{n}` 序号。无标记模式保留用途，不输出厂商标签。原 SKILL.md 和旧附件保留给原合同。

仅当已经覆盖对应官方内容方法，才一起写明 `coversContent` 包名与 `coversContentDigest` 整包摘要。修改内容包后需核对方法是否仍然等价。LTX 同包双用途按自身摘要识别。用户选择的独立创作方法仍单独应用。声明不改变轮数、扩写授权或资源访问权限。
