# JZ Illustrations

> 把文章里的判断、流程、状态和隐喻，变成白底、手绘、怪诞但清爽的粤语正文配图。
>
> 16:9 横版 | JEFF / zita 彩色 Q 版主角 | 纯白黑线手绘环境 | 自然粤语短标注 | Codex Skill

## 项目说明

JZ Illustrations 是基于 [Ian Xiaohei Illustrations 原仓库](https://github.com/helloianneo/ian-xiaohei-illustrations)制作的个人定制改编。它与原项目一样采用 MIT License，并保留原作者 Ian（伊恩）的署名与来源；详情见 [LICENSE](LICENSE) 和 [NOTICE.md](NOTICE.md)。

这个 Codex Skill 用来为中文文章、帖子、博客、Notion 文档和方法论内容规划、生成或编辑正文配图。它会先理解文章里的认知锚点，再把一个判断、流程、结构、状态或隐喻变成一张有记忆点的 16:9 手绘解释图，而不是商业插画或 PPT 信息图。

JEFF 与 zita 是地位平等的彩色 Q 版主角。每张图按当前认知锚点选择 JEFF 单人、zita 单人或双人互动；双人只用于协作、交接、分工或观点对照。环境保持纯白、黑色细线手绘，人物保留各自发型、面部、服装轮廓和主要配色。

除非用户指定其他语言或要求无文字，图内中文默认使用以简体字为主的自然粤语，并保留必要粤语字，如喺、唔、咗、啲、嚟、冇。专有名词、产品名、代码、英文缩写和技术术语保持原样。

一句话：**让 AI 不只是“配一张图”，而是把文章里的一个关键认知动作画出来。**

## 触发方式

安装后可以直接显式调用：

```text
Use $jz-illustrations 为呢篇文章规划 5 张正文配图。
```

也可以用这些触发说法：`JZ skill`、`jz skill`、`JZ配图`、`jz配图`。

## 适合谁用

特别适合：

- 写中文或粤语文章，需要正文配图和文章插图的人；
- 做知识型、方法论、AI 工作流内容的人；
- 想把抽象判断画成具体隐喻的人；
- 想要比 PPT 信息图更轻、更怪、更有个人识别度的视觉风格的人；
- 用 Codex 做内容生产，希望稳定复用一套视觉语言的人。

不适合：

- 商业插画、品牌 KV 或精致扁平插画；
- 传统 PPT 信息图、复杂架构图或正式流程图；
- 儿童卡通、可爱 IP 或表情包风格；
- 把大量正文或完整课程页塞进一张图；
- 严格可编辑的矢量源文件。

## 默认产出

- 16:9 横版正文配图；
- 一篇文章的 4-8 张 shot list；
- 每张图的主题、核心意思、结构类型、JEFF/zita 选择、人物动作和粤语标注建议；
- 单独的最终 PNG 图片，保存到 workspace 的 `assets/<article-slug>-illustrations/`。

默认不输出 PPTX、PDF、Keynote、SVG、HTML、Canvas 可编辑图、商业海报或大段文字型信息图。

## 视觉风格

- 纯白背景，不要纸纹、米色、阴影或渐变；
- 环境是黑色细线手绘，线条轻微抖动；
- JEFF 与 zita 保持彩色 Q 版身份和主要配色；
- 大量留白，主体只占画面约 40%-60%；
- 只用少量红色、橙色、蓝色粤语手写批注，不重染整个场景；
- 一张图只表达一个核心动作、结构、状态或隐喻；
- 只让按认知锚点选中的人物参与核心动作；
- 怪诞、有创意、清爽，但不幼稚、不卖萌。

## 最新角色与视觉预览

本版本使用 JEFF 与 zita 彩色 Q 版双主角。以下是 Skill 实际加载的身份参考图，而不是原项目的黑色小人。

| JEFF | zita |
| --- | --- |
| <img src="jz-illustrations/assets/characters/jeff/jeff-identity.png" width="280" alt="JEFF 新版身份参考" /> | <img src="jz-illustrations/assets/characters/zita/zita-identity.png" width="280" alt="zita 新版身份参考" /> |

### 动作参考

| JEFF 操作 | zita 观察 |
| --- | --- |
| <img src="jz-illustrations/assets/characters/jeff/jeff-action-operate.png" width="260" alt="JEFF 操作参考" /> | <img src="jz-illustrations/assets/characters/zita/zita-action-observe.png" width="260" alt="zita 观察参考" /> |

以上参考用于保持人物身份、配色与服装，不是正文配图的固定构图。正文每张图仍需依据文章重新设计隐喻。

### 原项目环境风格校准（历史素材）

[查看原项目示例图片](examples/images/)。这些历史图片中的黑色小人**不属于 JZ 新版角色系统**，仅用于参考白底、线条密度、留白和点缀色，不得作为人物身份或构图模板。

## 安装

从仓库下载或克隆后，把仓库内的 `jz-illustrations/` 子目录复制到 Codex skills 目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R ./jz-illustrations "${CODEX_HOME:-$HOME/.codex}/skills/"
```

安装后这样调用：

```text
Use $jz-illustrations 为呢篇粤语文章设计并生成 5 张正文配图。
```

## 使用示例

### 只做配图规划

```text
Use $jz-illustrations 先唔好生图。
分析下面篇文章边啲位置值得配图，输出约 5 张 shot list。
每张写清楚：放喺边段后、主题、核心意思、结构类型、选择 JEFF、zita 或两人、各自动作同位置、建议粤语标注词。

<粘贴文章>
```

### 直接生成正文配图

```text
Use $jz-illustrations 将下面篇文章生成 4 张怪诞正文配图。
要求：16:9 横版、纯白背景、环境用黑色细线手绘、人物保持彩色 Q 版、少量红橙蓝粤语手写批注。

<粘贴文章>
```

### 为单个概念生成一张图

```text
Use $jz-illustrations 为“信任唔系嗌出嚟，系一块证据一块证据铺过去”生成一张正文配图。
按认知锚点选择最合适嘅单人或双人动作，画面要怪诞但清爽。
```

### 去掉标题或错误文字

```text
Use $jz-illustrations 帮我编辑呢张图，去掉左上角“流程图”标题，其他内容保持不变。
```

### 替换旧黑色角色

```text
Use $jz-illustrations 编辑呢张旧图：移除原有黑色角色，用提供嘅 JEFF 身份参考图替换。
JEFF 放喺画面中间偏右，双手推动旧机器；zita omitted。其他内容保持不变。
```

更多示例见 [examples/prompts.md](examples/prompts.md)。

## 工作流程

1. 读取文章、Markdown、Notion 内容、截图或用户给的主题。
2. 提炼核心观点、认知转折、流程结构和适合视觉化的段落。
3. 先输出 shot list：每张图只选一个认知锚点。
4. 选择结构类型：Workflow、系统局部、前后对比、角色状态、概念隐喻、方法分层、地图路线或小漫画分镜。
5. 重新发明一个低科技、怪诞但成立的物理隐喻。
6. 按认知锚点选择 JEFF、zita 或双人互动，并分别定义动作与位置。
7. 每张图单独调用图像模型生成。
8. 按 QA checklist 检查：白底、留白、人物身份/数量/动作/位置、粤语标注、非 PPT 感、非旧案例复刻。
9. 保存最终 PNG，并报告用途和路径。

## 目录结构

```text
.
├── README.md
├── LICENSE
├── NOTICE.md
├── assets/
│   └── ian-wechat-qr.jpg
├── examples/
│   ├── images/
│   └── prompts.md
└── jz-illustrations/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── assets/
    │   ├── characters/
    │   └── examples/
    └── references/
        ├── style-dna.md
        ├── character-system.md
        ├── composition-patterns.md
        ├── prompt-template.md
        └── qa-checklist.md
```

真正需要安装到 Codex 的是子目录 `jz-illustrations/`。根目录的 README、LICENSE、NOTICE 和 examples 是分享文档。

## 注意事项

- 图片文字越短越稳定。
- 每张图只讲一个核心结构，不要把文章做成说明书。
- 所选人物必须承担核心动作；如果去掉人物画面仍然完全成立，说明人物太装饰了。
- 示例图只用于校准环境线条密度、留白和颜色克制，不用于人物身份参考，也不要复刻构图。
- AI 图像模型可能出现错字、幻觉标签、人物身份漂移或多余标题，生成后需要检查。
- 如果文字错误严重，优先减少标注词并重生成。

## 原项目与作者

本项目保留对原作者 Ian（伊恩）和原项目的明确归属：

- [Ian Xiaohei Illustrations（原仓库）](https://github.com/helloianneo/ian-xiaohei-illustrations)
- [Ian Handdrawn PPT](https://github.com/helloianneo/ian-handdrawn-ppt)
- [Ian 的 GitHub](https://github.com/helloianneo)
- [Ian 的网站](https://www.ianneo.xyz)

## License

Personal MIT-licensed adaptation. See [LICENSE](LICENSE), [NOTICE.md](NOTICE.md), and the [original repository](https://github.com/helloianneo/ian-xiaohei-illustrations).
