# 优化 H3-Image 生图提示词

状态：`source-approved`。版本：`1.1.0`。工作流：`clips-v1`。包目录：`skills/h3-image-prompt-writing`。

## 用途

为 MiniMax H3-Image 整理文生图与参考图编辑提示词，使用有序 Picture 引用、稳定 Subject 定义和明确的保留关系，保留用户事实与画内文字。供图片工作台优化提示词使用。

## 适用场景

正在使用比格熊创作工作台、并选择了上述用途的作者。 声明用途：optimize-image-prompt。

## 优化什么

- 应用输入与输出
- 文生图
- 参考图编辑
- 交付检查
- 来源

这些标题来自该包正文的章节，不是另一套执行规则。真正执行以包内 `SKILL.md` 为准。

## 输入

使用当前工作台已经提供的描述、选定素材和冻结参数。布局包还会读取自己的 `references/layout.json`。没有被该包声明的素材不是必需项。

## 输出

- 在已有图片提示词上标出可改进处并给出修订稿，保留原稿。

## 可预期效果

设计用途来自该包正文。本仓库没有为这个方法附上模型实测前后对照。

## 安装与启用

在比格熊中使用目录或 ZIP 导入 `skills/h3-image-prompt-writing`，预览后确认替换。单文件导入会丢掉 references 等附件，带布局的包不要只用单文件。

## 示例

示例状态：待制作。没有前后对照，不能写成已经证明的提升。

## 限制

- 宿主只执行当前合同里存在的用途和 `clips-v1`。
- 本页不保证跨模型质量、身份完全一致或固定帧数。

[下载 1.1.0 安装包](https://r.bgxiong.com/client/ai-story/bgxiong-content-skills/h3-image-prompt-writing-1.1.0.zip)。
