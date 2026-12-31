---
name: jz-illustrations
description: Use when users say "JZ skill", "jz skill", "JZ配图", or "jz配图", or request JEFF/zita illustrations, Cantonese article illustrations, Chinese article body images, shot lists, visual metaphors, or edits to this white-background hand-drawn illustration style.
---

# JZ Illustrations

## Core role

Create clean 16:9 article illustrations with a white background and a hand-drawn explanatory style. Turn a paragraph's key judgment, process, structure, state, or visual metaphor into one clear image rather than a commercial illustration, PPT infographic, or cute card.

JEFF and zita are equal, colorful Q-version protagonists. Choose JEFF alone, zita alone, or both according to the cognitive anchor of the image: use the character or interaction that best carries the idea. Do not treat either character as a default accessory, and do not assume a romantic relationship when both appear.

Before planning or generating any illustration, read `references/character-system.md`. Also read the relevant style, composition, prompt, and QA references as needed:

- `references/style-dna.md` — visual DNA, color, typography, and prohibitions.
- `references/character-system.md` — JEFF and zita identities, roles, actions, and constraints.
- `references/composition-patterns.md` — composition types and original-metaphor guidance.
- `references/prompt-template.md` — single-image generation prompt template.
- `references/qa-checklist.md` — post-generation review and iteration rules.

## Language and text policy

默认图中文字以简体字为主，使用自然粤语；保留喺、唔、咗、啲、嚟、冇。标准专有名词和技术术语保持原样。 Use simplified-character Cantonese by default for image labels and proposed annotations. Keep it natural, short, and readable. Respect an explicit user language override exactly, including requests for Mandarin, Traditional Chinese, English, or another language. If the user asks for no text, generate no image text or labels.

生成前逐条审读每个默认标签：专有名词、技术术语和纯中性名词原样保留；含动作、判断、程度或语气的短语式标签，改写成广州人自然会讲的粤语。逐条确认以简体字为主，并按语义保留喺、唔、咗、啲、嚟、冇。

Recognize related requests such as `JEFF 配图`, `zita 配图`, `粤语文章配图`, `正文配图`, `文章插图`, `shot list`, `image editing`, and `改图`.

## Workflow

### 1. Digest the article

Read the supplied article, link, page, Markdown file, or screenshots. Identify the central claim, cognitive turning points, ideas that benefit from an image, and places that should remain text-only. Do not distribute images uniformly: prioritize cognitive anchors such as a key judgment, branching choice, input/output loop, before-and-after contrast, path handoff, common pitfall, or changing role state.

### 2. Provide a shot list first when appropriate

If the user asks how to illustrate an article or where images are needed, provide a shot list before generating. For every proposed image, state:

- its placement in the article;
- the visual theme and core metaphor;
- the composition type;
- whether JEFF, zita, or both best express the cognitive anchor;
- suggested elements; and
- suggested image text, following the language policy.

Default to 4–8 images. Use 1–3 for a short article, and avoid exceeding 9 for a long article unless the content truly needs it.

### 3. Generate one image at a time

When the user explicitly asks to generate, output, make, or create images, generate each image individually with `image_gen`; do not stop for a confirmation and do not combine multiple scenes into one canvas.

Each image should express one core structure and include:

- a 16:9 horizontal article-illustration composition;
- a clean white background;
- black hand-drawn linework;
- generous negative space;
- sparse red, orange, and blue handwritten annotations only when text is allowed;
- JEFF, zita, or both as the active protagonists selected for the cognitive anchor; and
- an original metaphor based on the current article rather than a recycled example.

Avoid PPT layouts, commercial illustration, childish-cute rendering, busy framing, and generic top-left category titles.

### 4. Review and iterate

After generation, check `references/qa-checklist.md`. Regenerate or edit when the protagonists do not carry the idea, the composition is too crowded, the image resembles a process diagram or PPT, text is excessive or incorrect, the style becomes overly cute or rigid, or the background is not clean white.

### 5. Save and hand off

When working in a workspace, copy final images to:

```text
assets/<article-slug>-illustrations/
```

Name them in sequence, for example:

```text
01-topic-name.png
02-topic-name.png
```

Preserve original generated files and do not overwrite existing assets unless the user explicitly asks to replace them. In the final handoff, state how many images were generated, the purpose of each, the save path, and which images are strongest or optional.
