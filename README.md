# 比格熊创作 Skill

这里收录比格熊数字导演工作站的创作 Skill。按你要完成的任务选择，可以润色短剧剧本、生成片段稿、整理多素材视频稿、规划关键帧、制作角色与场景参考图，或为指定模型整理提示词。

[查看 正式 Skill](docs/skills/INDEX.zh-CN.md#可在线安装) · [浏览教学示例](docs/skills/INDEX.zh-CN.md#教学示例) · [比格熊官网](https://www.bgxiong.com)

## 按任务选 Skill

- **润色剧本或写片段稿**。选「短剧剧本润色与片段稿生成」1.11.0。文学稿保留原话和因果，片段稿按动作安排镜头，核对多人站位、说话者、道具与素材引用。需要强化港式武侠或现代写实搏击时，可选对应专项。[剧本与片段稿](docs/skills/INDEX.zh-CN.md#剧本与片段稿)
- **整理多素材视频稿**。按目标模型选择「整理 H3 多素材视频稿」「整理 Seedance 视频稿」「整理万相视频稿」「整理 HappyWan 多素材视频稿」或「整理可灵多素材视频稿」，用来核对动作、台词、时间与素材用途。没有专用内容方法时，选「整理视频稿」。[剧本与片段稿](docs/skills/INDEX.zh-CN.md#剧本与片段稿)
- **从片段稿选关键帧**。片段稿确认后，选「片段关键帧与生图提示词」1.7.0。它按宿主阶段分开选帧和写词，顶部列出场景、主角与道具，要求挂上参考图、不走纯文生，并写清双基准朝向和光线，为文戏、武戏或混合戏的已选帧写生图提示词。[镜帧规划](docs/skills/INDEX.zh-CN.md#镜帧规划)
- **做写实夸张喜剧画面**。选「真人卡通夸张表演」1.1.1，为夸张喜剧写单张分镜关键帧图提示词和对应视频动态提示词，保持真实电影实拍质感，同时做 L1–L3 橡皮脸失调变形（咆哮、狂笑、惊恐、嚎哭）、低机位超广角全身拉伸和《功夫》式前扑追逐等夸张表演；用户锁定场景/机位/光线时严格只改指定内容。[生图提示词](docs/skills/INDEX.zh-CN.md#生图提示词)
- **做 2D 手绘夸张卡通画面**。选「手绘卡通夸张表演」1.0.0，以黄金时代《猫和老鼠》赛璐璐质感结合周星驰式无厘头五官失调（眼球弹射、巨口咆哮、橡皮管拉伸），支持锁定原场景只改人物或全场景手绘重绘，纯净无字。[生图提示词](docs/skills/INDEX.zh-CN.md#生图提示词)
- **制作角色或场景参考图**。按需选择多角度定妆、服装正背与细节、九种表情或场景四向参考。[角色与场景参考图](docs/skills/INDEX.zh-CN.md#角色与场景参考图)
- **优化生图提示词**。按当前图片模型选择 FLUX.2、H3-Image、Qwen Image 2.1 或 Seedream 5.5。[生图提示词](docs/skills/INDEX.zh-CN.md#生图提示词)
- **将视频成稿转成模型提示词**。按当前视频模型选择 H3 1.4.2、HappyWan、Seedance、可灵、LTX-2.5、万相或通用写法。[视频模型格式](docs/skills/INDEX.zh-CN.md#视频模型格式)
- **为商品策划短视频**。选「商品短视频策划与分镜」，用商品图和说明制作带货视频方案及逐镜头稿。[电商视频](docs/skills/INDEX.zh-CN.md#电商视频)
- **为故事预告或片头做粗剪**。选「故事预告可视化粗剪」，供 Manduo 按目标时长从已有素材里挑选镜头并排出粗剪顺序。[剧本与片段稿](docs/skills/INDEX.zh-CN.md#剧本与片段稿)
- **精修已有视频中的一个人**。用[视频按人精修](docs/skills/video-person-edit.zh-CN.md)跟踪指定人物，增强远景小脸的清晰度，再对照原片审查候选。

## 在线安装

1. 在工作站打开「设置 → 创作 → 技能更新」，点击「检查更新」。
2. 按新名称找到所需的 Skill，选择安装。已装旧版的用户可先在「技能管理」卸载旧包，再回到「技能更新」安装。
3. 回到对应工作台，在 Skill 选择器里选用。也可在技能详情页下载 ZIP，保留完整压缩包并在工作站导入。

原「文戏片段静帧设计」和「武戏片段静帧设计」已合并进「片段关键帧与生图提示词」，当前版本 1.10.0。[合并版说明](docs/skills/action-clip-keyframe-design.zh-CN.md) · [官方在线索引](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/latest.json)

## 当前正式版本

| Skill | 版本 |
| --- | --- |
| [短剧剧本润色与片段稿生成](docs/skills/reference-led-clip-writing.zh-CN.md) | 1.11.0 |
| [片段关键帧与生图提示词](docs/skills/action-clip-keyframe-design.zh-CN.md) | 1.10.0 |
| [优化武侠打斗片段稿](docs/skills/action-fight-prompt.zh-CN.md) | 2.1.1 |
| [优化写实搏击片段稿](docs/skills/optimize-clip-fight.zh-CN.md) | 1.1.3 |
| [整理 H3 多素材视频稿](docs/skills/h3-multi-reference-content.zh-CN.md) | 1.0.5 |
| [整理 Seedance 视频稿](docs/skills/seedance-multi-reference-content.zh-CN.md) | 1.0.0 |
| [整理万相视频稿](docs/skills/wan-multi-reference-content.zh-CN.md) | 1.0.0 |
| [整理视频稿](docs/skills/video-multi-reference-content.zh-CN.md) | 1.0.0 |
| [整理 HappyWan 多素材视频稿](docs/skills/happywan-multi-reference-content.zh-CN.md) | 1.0.0 |
| [整理可灵多素材视频稿](docs/skills/kling-multi-reference-content.zh-CN.md) | 1.0.0 |
| [故事预告可视化粗剪](docs/skills/story-trailer-roughcut.zh-CN.md) | 0.1.1 |
| [视频按人精修](docs/skills/video-person-edit.zh-CN.md) | 1.0.0 |
| [角色多角度定妆图](docs/skills/character-multi-angle-reference.zh-CN.md) | 1.1.2 |
| [角色服装正背与细节图](docs/skills/character-costume-reference.zh-CN.md) | 1.1.2 |
| [角色九种表情参考图](docs/skills/character-expression-nine-grid.zh-CN.md) | 1.1.2 |
| [场景四向参考图](docs/skills/scene-four-angle-reference.zh-CN.md) | 1.4.3 |
| [优化 FLUX.2 生图提示词](docs/skills/flux2-prompt-writing.zh-CN.md) | 1.0.1 |
| [优化 H3-Image 生图提示词](docs/skills/h3-image-prompt-writing.zh-CN.md) | 1.1.0 |
| [优化 Qwen Image 2.1 生图提示词](docs/skills/qwen-image-2-1-prompt-writing.zh-CN.md) | 1.2.2 |
| [优化 Seedream 5.5 生图提示词](docs/skills/seedream-5-5-prompt-writing.zh-CN.md) | 1.0.4 |
| [真人卡通夸张表演](docs/skills/photoreal-slapstick-comedy.zh-CN.md) | 1.2.0 |
| [手绘卡通夸张表演](docs/skills/handdrawn-slapstick-comedy.zh-CN.md) | 1.0.0 |
| [转为 H3 视频提示词](docs/skills/h3-prompt-writing.zh-CN.md) | 1.4.2 |
| [转为 HappyWan 视频提示词](docs/skills/happywan-prompt-writing.zh-CN.md) | 1.1.0 |
| [转为 Seedance 视频提示词](docs/skills/seedance-prompt-writing.zh-CN.md) | 1.3.0 |
| [转为可灵视频提示词](docs/skills/kling-prompt-writing.zh-CN.md) | 1.5.0 |
| [编写 LTX-2.5 视频提示词](docs/skills/ltx-2-5-prompt-writing.zh-CN.md) | 1.5.0 |
| [转为万相视频提示词](docs/skills/wan-prompt-writing.zh-CN.md) | 1.3.0 |
| [转为通用视频提示词](docs/skills/generic-video-prompt-writing.zh-CN.md) | 1.2.0 |
| [商品短视频策划与分镜](docs/skills/product-short-video.zh-CN.md) | 1.3.1 |

## 编写与维护

`skills/` 保存正式安装包的源码，`examples/teaching/` 保存教学示例。工作站按 Skill 声明的 `clips-v1` 工作流和适用入口加载并执行。维护者从正式目录构建安装包，经生产签名后发布，并从公网核验 ZIP 和索引。

[编写规范](docs/SPECIFICATION.zh-CN.md) · [从零编写](docs/CREATE-FROM-SCRATCH.zh-CN.md) · [修改已有 Skill](docs/EDIT-EXISTING.zh-CN.md) · [发布路径](RELEASE_OUTPUTS.md)

## 许可

本仓内容使用自定义许可，可学习及用于自有项目，禁止将本仓材料单独制成付费技能包销售。完整条款见 [LICENSE](LICENSE)。

微信公众号「天途影像」 · [比格熊开发治理 Skill](https://www.bgxiong.com/goods/9p65SRB2Sl)
