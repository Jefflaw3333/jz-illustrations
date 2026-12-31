# 生图提示词模板

每张图单独生成。根据正文内容替换变量，不要把多张图拼在一起。

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Visual DNA:
Pure white background. Minimalist black hand-drawn line art for the environment. Slightly wobbly pen lines. Lots of empty white space. Sparse red/orange/blue handwritten annotations; never recolor the whole scene with them. Keep JEFF and zita as colorful Q-version characters. Clean absurd product-sketch feeling. No gradients, no shadows, no paper texture, no complex background, no commercial vector style, no PPT infographic look, no cute mascot poster, no children's illustration, no realistic UI.

Recurring protagonists:
Use the supplied reference images for JEFF, zita, or both. They are equal colorful Q-version protagonists. Preserve each person's recognizable hair, face, clothing silhouette, and primary colors. Place each named character in a distinct position and give each a distinct core action. Do not add a black creature, fallback mascot, duplicate person, merged face, swapped outfit, or third protagonist.

For planned multi-state or comic-panel compositions, allow one intentional depiction of the same selected protagonist in each planned state or panel, preserving identity across states and panels. Here, "duplicate person" means an unintended second copy within the same state or panel, or an extra copy beyond the planned one-per-state/panel depiction.

Visible-language policy:
Unless the user requests another language or no text, write all visible Chinese in natural Cantonese using mainly simplified characters. Keep necessary Cantonese characters such as 喺、唔、咗、啲、嚟、冇. Prefer 2–8-character labels and at most 5–8 labels. Preserve proper nouns, product names, code, English abbreviations, and technical terms exactly. Do not translate ordinary Mandarin word-for-word and do not pile up slang.

生成前逐条审读每个默认标签：专有名词、技术术语和纯中性名词原样保留；含动作、判断、程度或语气的短语式标签，改写成广州人自然会讲的粤语。逐条确认以简体字为主，并按语义保留喺、唔、咗、啲、嚟、冇。

Theme:
{正文配图主题}

Structure type:
{结构类型：Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{按当前认知锚点选择 JEFF 单人、zita 单人或 JEFF 与 zita 双人互动；说明主要物件和信息如何流动}

JEFF action and position:
{JEFF 出场时填写；不出场写 omitted}

zita action and position:
{zita 出场时填写；不出场写 omitted}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Visible labels:
{标注词1} / {标注词2} / {标注词3} / {标注词4} / {可选标注词5}

Color use:
Black for environmental line art. Preserve each protagonist's primary colors. Orange for main flow/path/arrows. Red only for key warnings/problems/results. Blue only for secondary notes or feedback/system state. Keep all accents sparse.

Constraints:
One image explains only one core structure. Keep the main subject around 40%-60% of the canvas. Preserve at least 35% blank white space. Follow the visible-language policy exactly. Do not write a title in the top-left corner. Do not write the structure type on the image. Do not make it a formal diagram, course slide, or dense explainer. Do not copy prior examples or reuse known case compositions unless explicitly requested; invent a fresh visual metaphor for this specific article. It should be clear but not instructional, interesting but not childish, strange but clean.
```

## 图像编辑提示

替换旧黑色角色：

```text
Edit the provided image using the supplied reference images for {JEFF, zita, or both}. Remove the old black character completely and replace it only with the selected referenced protagonist or protagonists. Preserve each selected person's recognizable hair, face, clothing silhouette, and primary colors. Use these separate placements and actions:

JEFF action and position:
{JEFF 出场时填写；不出场写 omitted}

zita action and position:
{zita 出场时填写；不出场写 omitted}

Do not change unrelated content: preserve the existing objects, labels, paths, environment line style, composition, aspect ratio, and image quality. Do not add a black creature, fallback mascot, unintended second copy within the same state or panel, extra copy beyond the planned one-per-state/panel depiction, merged face, swapped outfit, or third protagonist. For a planned multi-state or comic-panel composition, allow one intentional depiction of the same selected protagonist in each planned state or panel and preserve identity across states and panels. Apply the visible-language policy only to text the user explicitly asks to add or correct.
```

去掉左上角标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same clean white background, matching the surrounding blank paper. Preserve everything else exactly: protagonists, labels, paths, line style, composition, aspect ratio, and image quality. Do not add any new text or objects.
```
