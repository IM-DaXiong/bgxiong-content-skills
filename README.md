## H3 multi-reference content 1.0.0

[Download ZIP and SHA256](https://github.com/IM-DaXiong/bgxiong-content-skills/releases/tag/h3-multi-reference-content-v1.0.0). Published archive was downloaded without credentials and matched all package files. Format and reproducible packaging checks passed; application installation and real model execution remain unverified.

## 优化 H3-Image 生图提示词下载与实测

[1.0.0 ZIP / SHA256](https://github.com/IM-DaXiong/bgxiong-content-skills/releases/tag/h3-image-prompt-writing-v1.0.0) · [应用实测与 A/B 结论](docs/skills/h3-image-prompt-writing-20261111-acceptance.md)。已安装并通过真实优化调用；本例未证明稳定质量提升。

# 比格熊创作技能

比格熊官网 [www.bgxiong.com](https://www.bgxiong.com)｜微信公众号：天途影像｜[比格熊开发治理 Skill](https://www.bgxiong.com/goods/9p65SRB2Sl)

本仓库是创作技能正文的可编辑源。比格熊数字导演工作站负责安装、权限、用途闭集和执行。这里不能新增宿主能力。

许可是仓库根 `LICENSE` 的自定义许可：可以学习，也可以在自有项目中使用；不能把这些材料单独做成付费技能包出售。这不是 OSI 开源许可证。

## 最新更新 · 武戏分镜与静帧


在工作站「设置 → 创作 → 技能更新」检查更新，也可下载 ZIP 手动导入。[安装包](https://github.com/IM-DaXiong/bgxiong-content-skills/releases/tag/action-clip-methods-20261126)

## 先读什么

1. [规范](docs/SPECIFICATION.zh-CN.md)
2. [从零写一个技能](docs/CREATE-FROM-SCRATCH.zh-CN.md)
3. [修改已有技能](docs/EDIT-EXISTING.zh-CN.md)
4. [技能目录](docs/skills/INDEX.zh-CN.md)

`skills/` 是从应用内置包原样收下的正式素材。`examples/teaching/` 只保留和正式包字节不同的教学变体。`packs/`、`examples/content-plan/`、`examples/generation-policy/`、`examples/optimize/` 和旧的 `contracts/v1/` 是历史私有包格式，不再是当前安装格式。

当前产品执行标识是 `metadata.bgx-workflow: clips-v1`。只有具有该标识并通过宿主兼容性校验的包可以执行。官方在线目录由本仓库按当前内容目录签名发行，客户端负责检查和安装。 [正式在线目录](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/latest.json)

## 官方 Skills CDN 上传

本地上传目录为统一交付根下的 `cdn-bgxiong-content-skills/`。目录平铺全部 ZIP、正式签名 `latest.json` 和 `SHA256SUMS.txt`。在 SFTP 打开 `/var/www/r.bgxiong.com/client/ai-story/bgxiong-content-skills/`，把本地上传目录内的文件一起拖进去。上传工具可调整顺序时，把 `latest.json` 放在队尾。全部传完后，从公网读回索引，并在「设置 → 创作 → 技能更新」点「检查更新」。

2026-11-29 生产签名索引序号 10 已上线。H3 视频 1.2.12、Qwen Image 2.1 1.1.3 和 H3-Image 1.0.2 收录 46 条已核实的生成目标声明。公网回读通过 20 个 ZIP、校验表和索引。索引 SHA-256 为 `96e155ebdd9eddecfcc93695421f94b0e621d4085e18e833a63f24af70fd582f`。[生产索引](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/latest.json)

2026-11-26 已发布序号 5，含 19 个包，宿主范围为 `>=0.6.1123, <0.7.0`。已从公网回读签名索引和全部 ZIP。索引 SHA-256 为 `b66cfbb9a7466724985c69742043ade3fa1c4a3e45642502b7258e599a294e8b`。

`scripts/publish_online_index.py` 复用标准包构建器，只接收 `source-approved` 的包。使用 `--prior-commit` 登记已核对的历史来源指纹，使用 `--signing-host` 和 `--public-trust` 在服务器完成签名并验证回执。CDN 源站用 `scripts/publish_online_cdn.py` 校验签名，先发布并回读不可变 ZIP，再更新并回读目录。正式首发序号为 1，兼容 `=0.6.1119`，已回读 16 个 ZIP，目录 SHA-256 为 `2030593f86e50474be9cdd4c1b6f24ead0696ff66155fd9d86b0bdc27bfc7ac3`。

在[创作 Skill 目录](docs/skills/INDEX.zh-CN.md)按任务查找在线安装包与教学示例。




比格熊官网 [www.bgxiong.com](https://www.bgxiong.com)｜微信公众号：天途影像｜[比格熊开发治理 Skill](https://www.bgxiong.com/goods/9p65SRB2Sl)
