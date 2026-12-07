# 片段关键帧与生图提示词

状态：`source-approved`。版本：`1.4.1`。工作流：`clips-v1`。包目录：`skills/action-clip-keyframe-design`。

## 用途

从确认后的片段稿选择关键帧，为已选帧写生图提示词。按当前一拍的叙事重点处理对白、反应、走位和动作，沿用真实参考和已确认的镜头。

## 适用场景

正在使用比格熊创作工作台、并选择了上述用途的作者。 声明用途：clip-frame-plan、clip-frame-prompt。

## 优化什么

- 从片段稿取一拍
- 对白、关系与混合戏选帧
- 让动作在静图里读得出来
- 按已确认的构图写生图提示词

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

- [下载 1.4.1 安装包](https://github.com/IM-DaXiong/bgxiong-content-skills/releases/download/action-clip-keyframe-design-1.4.1/action-clip-keyframe-design-1.4.1.zip)。

## 摄影参考

《洛奇》摄影师 James Crabe 回顾了用多个角度和长焦覆盖拳台动作的取舍。[美国电影摄影师协会访谈](https://theasc.com/article/the-photography-of-rocky/)

同机位不同焦段的裁切对照说明了拍摄距离对透视的影响。[ASC 镜头透视对照](https://theasc.com/article/understanding-lens-distortion/)

技能里的等效焦段范围是本项目的构图建议。
