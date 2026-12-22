## 创作 Skills 和第三方适配器测完直接发布（2026-12-20，长期有效）

用户已授权将每次完成修改并通过定向测试的创作 Skill 和第三方适配器直接发布到正式 CDN，供用户在客户端通过在线更新做人工验收。无需逐次提醒或再次确认，人工验收安排在上线后。仅发布本次通过测试的项目，保留其他版本和并行成果。若当次明确暂停发布，按当次要求执行。

按对应仓库要求升版、提交推送、打包验签、归集和发布预检。先传完整成品和配套文件，再更新在线索引，不覆盖同版本。发布后从公开入口回读索引和包，核对版本、签名和摘要，确认客户端能发现本次更新，记录证据和未验项。失败时继续排查复验，未通过测试或校验不得发布。此授权不含主程序发行。

## GitHub Releases 同步 zip（2026-12-23，长期有效）

只要创作 Skill 有更新并形成正式版本，除提交、推送源码并同步正式 CDN 外，还必须把该版本的 zip 同步到本仓 GitHub Releases（`IM-DaXiong/bgxiong-content-skills`）。每个正式版本单独一个 Release：标签和附件名使用 `<skill-id>-<version>`，附件为该版本已经校验、且与正式 CDN 同版本一致的 zip。

已存在且 SHA-256 一致的同版本 Release 不重复上传，也不覆盖同版本附件。不得把旧版本 zip 当作当前版本发布。发布后从 GitHub Releases 回读附件，核对文件名、版本和 SHA-256。未通过校验的包不得上传。

> **BAS-3 修订 / 用户 t372–t374 / 2026-11-23**：以仓库根为基准，唯一交付根 `../bgxiong-00-release` 下必须直接平级 `dev-项目名`、`release-项目名`、`cdn-项目名`、`deploy-项目名`，不再有编号分类/主机名/client/ai-story导航外壳。进入项目目录就选/拖成品；包内模块/平台结构照旧，CDN实际对象键不变。按本仓 RELEASE_OUTPUTS.md；同项目/用途/类型/平台/渠道只保留有版本/构建证据的最新完整成品，核验后删旧版，不按复制mtime判断；运行安装目录、源码、配置、缓存不迁移。

> **BAS-3 / 用户2026-11-23 / 所有智能体必读**：最终发行、开发/测试编译、开发人员拿走测试、CDN/部署成果唯一归集根为 `../bgxiong-00-release`。开工及交付前必读本仓 [RELEASE_OUTPUTS.md](RELEASE_OUTPUTS.md)，按目的地保留整套相对布局并归集；不得只报旧target/dist/artifacts路径称交付。本条覆盖旧“仓内目录为最终交付根”的开发环境表述；源码/工具缓存、正在运行的EXE、适配器本机开发安装归档和最终用户安装/EXE旁协议不迁移。

# 作者与智能体规则

- **四仓平级与 SDK（用户2026-11-10）**：从同级主仓 `../bgxiong-ai-story` 定位同一开发根。四个 checkout 固定为 bgxiong-ai-story、bgxiong-third-party-adapters、bgxiong-adapter-sdk、bgxiong-content-skills。SDK 远程为 `https://github.com/IM-DaXiong/bgxiong-adapter-sdk.git`，2026-11-11 起公开，说明文档采用该仓根目录 LICENSE 的 MIT 许可。主程序按需求驱动 SDK 更新，默认同步最新并在本批固定输入。缺仓从登记远程克隆到准确目录，禁止替代真源。创作 Skill（含 H3）只在本仓治理，提交推送后按锁生成宿主副本。见[四仓规范](../bgxiong-ai-story/docs/dev/guides/20261107-GUIDE-三仓平级与创作Skill唯一治理目录.md)。

先读 `docs/SPECIFICATION.zh-CN.md`、`contracts/snapshots/` 里的宿主合同快照，以及 `docs/HOST-CAPABILITIES.zh-CN.md`。

- 只使用快照里的当前用途和 `clips-v1`。
- 不要发明工具、字段、权限、输出 schema 或宿主没有读取的布局键。
- 不要把技能正文写回应用业务代码，不要要求用户改安装目录。
- 讲解效果时区分设计用途和已经做过的样例。没有样例就写待制作。
- 所有技能按实际来源与当前合同统一校验，不按模型或包名禁止发行。H3 当前为项目自编兼容方法，与其余技能同等收录、修改和安装；不收录未获许可的第三方原文。
- 旧的 `skill.manifest.json`、`local.*` 和 pipeline 私有包只作为历史材料，不作为新技能模板。
