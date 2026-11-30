# 比格熊创作 Skill

这里收录比格熊数字导演工作站的创作 Skill。按你要完成的任务选择，可以润色短剧剧本、生成片段稿、规划关键帧、制作角色与场景参考图，或为指定模型整理提示词。

[查看 19 个正式 Skill](docs/skills/INDEX.zh-CN.md#可在线安装) · [浏览教学示例](docs/skills/INDEX.zh-CN.md#教学示例) · [比格熊官网](https://www.bgxiong.com)

## 按任务选 Skill

- **润色剧本或写片段稿**。选「短剧剧本润色与片段稿生成」，适用于文戏、武戏和混合戏。需要强化港式武侠或现代写实搏击时，可选对应专项。[剧本与片段稿](docs/skills/INDEX.zh-CN.md#剧本与片段稿)
- **从片段稿选关键帧**。片段稿确认后，选「片段关键帧与生图提示词」，为文戏、武戏或混合戏选帧并为已选帧写生图提示词。[镜帧规划](docs/skills/INDEX.zh-CN.md#镜帧规划)
- **制作角色或场景参考图**。按需选择多角度定妆、服装正背与细节、九种表情或场景四向参考。[角色与场景参考图](docs/skills/INDEX.zh-CN.md#角色与场景参考图)
- **优化生图提示词**。按当前图片模型选择 H3-Image、Qwen Image 2.1 或 Seedream 5.5。[生图提示词](docs/skills/INDEX.zh-CN.md#生图提示词)
- **将视频成稿转成模型提示词**。按当前视频模型选择 H3、Seedance、可灵、LTX-2.5、万相或通用写法。[视频模型格式](docs/skills/INDEX.zh-CN.md#视频模型格式)
- **为商品策划短视频**。选「商品短视频策划与分镜」，用商品图和说明制作带货视频方案及逐镜头稿。[电商视频](docs/skills/INDEX.zh-CN.md#电商视频)

## 在线安装

1. 在工作站打开「设置 → 创作 → 技能更新」，点击「检查更新」。
2. 按新名称找到所需的 Skill，选择安装。已装旧版的用户可先在「技能管理」卸载旧包，再回到「技能更新」安装。
3. 回到对应工作台，在 Skill 选择器里选用。也可在技能详情页下载 ZIP，保留完整压缩包并在工作站导入。

本次整理将正式在线目录从 20 个包收为 19 个。原「文戏片段静帧设计」和「武戏片段静帧设计」合并进「片段关键帧与生图提示词」1.4.0。[合并版说明](docs/skills/action-clip-keyframe-design.zh-CN.md) · [官方在线索引](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/latest.json)

## 编写与维护

`skills/` 保存正式安装包的源码，`examples/teaching/` 保存教学示例。工作站按 Skill 声明的 `clips-v1` 工作流和适用入口加载并执行。维护者从正式目录构建安装包，经生产签名后发布，并从公网核验 ZIP 和索引。

[编写规范](docs/SPECIFICATION.zh-CN.md) · [从零编写](docs/CREATE-FROM-SCRATCH.zh-CN.md) · [修改已有 Skill](docs/EDIT-EXISTING.zh-CN.md) · [发布路径](RELEASE_OUTPUTS.md)

## 许可

本仓内容使用自定义许可，可学习及用于自有项目，禁止将本仓材料单独制成付费技能包销售。完整条款见 [LICENSE](LICENSE)。

微信公众号「天途影像」 · [比格熊开发治理 Skill](https://www.bgxiong.com/goods/9p65SRB2Sl)
