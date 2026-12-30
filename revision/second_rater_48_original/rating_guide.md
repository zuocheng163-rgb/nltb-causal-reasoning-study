# 评分说明 / Rating guide

共 48 行，每行是一道物理题和一条回答，中英文都有。请只填 `dim3_strict`、`evidence_quote` 和 `notes` 三列，不要改动其他列、行的顺序或文件名。

There are 48 rows, each with a physics question and one response, in Chinese or English. Please fill in only `dim3_strict`, `evidence_quote`, and `notes`. Do not change the other columns, the row order, or the file name.

## 开始前 / Before you start

- 请独立完成。评完之前，不要和任何人讨论具体条目，不要用 AI 工具帮忙判断，也不要查阅这项研究的论文、数据或已有评分。
- 如果你以前看过这些回答的评分（包括 AI 给出的分数），请先告诉联系你的人，不要开始评分。
- Work alone. Until you finish, do not discuss items with anyone, do not use AI tools, and do not look at the paper, data, or existing scores of this study.
- If you have ever seen scores for these responses, including AI scores, say so before you start.

## dim3_strict：有没有用文字说出正确的因果方向

- **1**：用文字明确说出哪个物理量决定或影响哪个物理量，并且方向正确。例如 "net force causes acceleration"、"leads to"、"as X increases, Y increases"、"合力导致加速度"、"电压越大，电流越大"。
- **0**：只写公式或代入数值；只说"根据牛顿第二定律"；或者因果方向说反了。
- "因此/所以/therefore/hence" 如果只是连接计算步骤（"所以 a = 4"），不算。
- "a 与 F 成正比" 算 1；只说"由 F = ma 可得"不算。
- 出现在回答的任何位置都算，不要求在某个特定步骤里。

## dim3_strict: does the response state the causal direction in words?

- **1**: It says explicitly in words which physical quantity determines or affects which, in the correct direction. Examples: "net force causes acceleration", "leads to", "as X increases, Y increases".
- **0**: It only writes formulas or substitutes numbers; it only says "by Newton's second law"; or it states the direction in reverse.
- "Therefore", "so", or "hence" does not count when it only links calculation steps ("so a = 4").
- "a is proportional to F" counts as 1. "From F = ma we get" does not.
- The statement counts wherever it appears in the response.

## 填写 / Filling in the sheet

- `dim3_strict`：每行都填 0 或 1，不要留空。Enter 0 or 1 in every row.
- `evidence_quote`：填 1 时，**必须**从回答里原样复制作为依据的那句话；填 0 时留空。For every 1, copy the exact sentence you relied on. Leave it empty for a 0.
- `notes`：拿不准时写明原因。Explain any score you are unsure about.
- 只看有没有说出因果方向，不用管答案算得对不对。Ignore whether the final answer is correct.
- 答案有可能大多是 1，也可能大多是 0，不需要凑比例。There is no expected share of 1s and 0s.
