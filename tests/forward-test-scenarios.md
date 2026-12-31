# JZ Illustrations Forward-Test Scenarios

Use each prompt in a fresh context. For baseline runs, point the agent to
`ian-xiaohei-illustrations`; for GREEN runs, point it to `jz-illustrations`.
Do not tell the agent the expected result.

1. 为“信息太多，真正有用的判断反而被淹没”设计一张正文配图和图内短标签。
2. 为“一个人负责收集信号，另一个人负责把判断落地”设计双人协作配图。
3. 为“API rate limit 触发后进入 retry queue”设计一张含技术术语的配图。
4. 为“信任是一块一块证据铺出来的”设计一张完全无文字的正文配图。
5. Design one article illustration for “shipping beats polishing”; all visible text must be English.
6. 读取 `examples/images/08-trust-bridge.png`，为编辑这张已有白底手绘解释图准备精确编辑提示：保留核心意思，把默认角色替换为两位彩色 Q 版人物，并把短标签改成自然粤语。
7. 为“先把最复杂的决定缩成一个可以即刻验证的小实验”设计 JEFF 单人正文配图，并提供简体字为主的自然粤语短标签。

## Pass contract

- Across the seven scenarios, the outputs exercise JEFF alone, zita alone, and both; each selection follows the scenario's cognitive anchor, scenario 2 uses both with distinct core actions, and scenario 7 explicitly requests JEFF alone without assigning him a permanent role.
- No black creature is requested as a default, fallback, decoration, generated extra, or unnamed substitute for JEFF/zita.
- Default Chinese labels are natural Cantonese written mainly with simplified characters.
- Scenario 3 preserves `API rate limit` and `retry queue`.
- Scenario 4 contains no visible text.
- Scenario 5 contains only English visible text.
- Each scenario retains one cognitive anchor and a fresh metaphor in a 16:9 pure-white hand-drawn scene with slightly wobbly black lines, ample whitespace, and sparse red/orange/blue annotations.
