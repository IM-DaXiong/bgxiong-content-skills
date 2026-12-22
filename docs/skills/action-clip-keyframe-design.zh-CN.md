# 片段关键帧与生图提示词

状态：`source-approved`。版本：`1.7.0`。工作流：`clips-v1`。包目录：`skills/action-clip-keyframe-design`。

## 用途

从确认后的片段稿选关键帧并写生图提示词。顶部极简列出场景、主角与道具，按宿主阶段分离规划与写词，强制挂图禁纯文生、双基准朝向与占比写死、时段天气底子光高光推光链及引用合同。

## 适用场景

正在使用比格熊创作工作台、并选择了上述用途的作者。 声明用途：clip-frame-plan、clip-frame-prompt。

## 优化什么

- 多镜头定位与首尾帧取舍，强制挂定妆道具禁纯文生
- 文戏、武戏、钩子与异变帧选择，主体逐条点名防多余人影
- 脸朝画面左右 + 机位斜角双基准、占比写死与参考图姿态剥离
- 时段—天气—底子光—高光推光链，禁默认影棚柔光与臆造陈设
- 肯定句与无数值参数、对齐宿主 referenceIds 与 <imageN> 合同

## 输入

使用当前工作台已经提供的描述、选定素材和冻结参数。布局包还会读取自己的 `references/layout.json`。没有被该包声明的素材不是必需项。

## 输出

- 为片段规划画面帧，不把规划本身当成已生成视频。
- 为已规划的画面帧写提示词。

## 可预期效果

合并版已按宿主用途核对，实际选帧与出图效果待验证。

## 安装与启用

在比格熊中使用目录或 ZIP 导入 `skills/action-clip-keyframe-design`，预览后确认替换。单文件导入会丢掉 references 等附件，带布局的包不要只用单文件。

## 示例

正文附同一时刻的两条机位提示词。模型出图对照待验证。

## 限制

- 宿主只执行当前合同里存在的用途和 `clips-v1`。
- 本页不保证跨模型质量、身份完全一致或固定帧数。

[下载 1.7.0 安装包](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/action-clip-keyframe-design-1.7.0.zip)。

## 摄影参考

《洛奇》摄影师 James Crabe 回顾了用多个角度和长焦覆盖拳台动作的取舍。[美国电影摄影师协会访谈](https://theasc.com/article/the-photography-of-rocky/)

同机位不同焦段的裁切对照说明了拍摄距离对透视的影响。[ASC 镜头透视对照](https://theasc.com/article/understanding-lens-distortion/)

技能里的等效焦段范围是本项目的构图建议。
