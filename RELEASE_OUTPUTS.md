> **BAS-3 修订 / 用户 t372–t374 / 2026-11-23**：以仓库根为基准，唯一交付根 `../bgxiong-00-release` 下必须直接平级 `dev-项目名`、`release-项目名`、`cdn-项目名`、`deploy-项目名`，不再有编号分类/主机名/client/ai-story导航外壳。进入项目目录就选/拖成品；包内模块/平台结构照旧，CDN实际对象键不变。按本仓 RELEASE_OUTPUTS.md；同项目/用途/类型/平台/渠道只保留有版本/构建证据的最新完整成品，核验后删旧版，不按复制mtime判断；运行安装目录、源码、配置、缓存不迁移。

# 本仓交付归集入口（BAS-3，2026-11-23）

从仓库根向上一级，在同一父目录定位唯一交付根 `../bgxiong-00-release`。所有智能体完成打包发行、开发/测试版编译或开发人员拿走测试前，必须按下表归集已完成成果；只报target/dist/旧artifacts路径不算交付。

完整权威合同（本机开发文档，不是对外SDK构建依赖）：`../bgxiong-ai-story/docs/dev/guides/20261123-GUIDE-unified-delivery-root.md`。本仓源码、缓存、运行路径与用户安装布局不改，密钥、私有配置、数据库/备份、源码checkout、缓存和日志不入交付目录；不移动正在运行的程序。

- **项目创作Skills发行ZIP**：旧 `dist/` → 唯一根下 `release-bgxiong-content-skills`。入口 `scripts/build_packages.py --check --output <目标>`。直接传统一根全新批次目录；不动全局bot技能库，不混入未许可原文。
- **生产CDN整批Skills**：旧 `publish_online_index.py --output指定目录` → 唯一根下 `cdn-bgxiong-content-skills/`。入口 `scripts/publish_online_index.py --output <目标>; publish_online_cdn.py`。ZIP、生产签名latest.json及既有公开验签材料同批；测试签名绝不进生产目录；本轮不签名/联网发布。

CDN项目平级目录只放该远端前缀的载荷，拖**其中内容**；本机 cdn-项目名 不是远端对象目录，不要作为包装层上传。ZIP/manifest/latest/index/signature/checksum必须同批，生产验签/资格/序号按原规范，不能用测试签名冒充生产。

若入口有输出参数，显式传对应目标；否则构建成功并完成现行验收后，用主仓`scripts/stage-delivery-output.py --source <完整已验成品> --relative <上表相对路径> --check`核对，再去掉--check归集。主仓不在本机时按相同规则人工白名单复制并核每文件摘要，不因此要求外部SDK用户安装主程序。自动归集入口与显式stage边界见权威合同；本次包含已确认交付成品迁移，但没有构建、打包、签名、上传或部署。源码内部工作目录/运行安装档案不因归集要求迁移。

完成前回报真实归集路径、版本/源码/平台、文件闭包与摘要、实际验证层及NOT_RUN；空目录/复制成功不能代替发布/真实运行验收。待签名、缺包、未归集或依赖原checkout的启动器均标待交付。

## GitHub Releases 同步 zip（2026-12-23，长期有效）

创作 Skill 更新并形成正式版本后，必须把该版本 zip 同步到 GitHub Releases：`https://github.com/IM-DaXiong/bgxiong-content-skills/releases`。这与归集到 `../bgxiong-00-release`、发布正式 CDN 是并列步骤，不能只推源码或只更新 CDN。

每个正式版本单独一个 Release，标签和附件名使用 `<skill-id>-<version>`。附件取已经校验的当前版本 zip，并与正式 CDN 同版本包核对 SHA-256。同版本已存在且摘要一致时不覆盖；旧版本 zip 不得作为当前版本上传。发布后回读 GitHub 附件，确认文件名、版本和摘要。
