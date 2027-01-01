# 6.006 Quiz 3（第三次小测）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 60 分钟，满分 60 分。不要在任何一题上停留太久。先浏览全部题目（skim），再按最能推进的顺序动手。
- 允许携带三张双面 letter-sized 的手写笔记。不允许 calculators、cell phones 及其他 programmable 或 communication devices。
- 把解答写在预留空白处。答题页会被扫描、按题拆分后分别评分。空白不够时写「Continued on S1」（或 S2），并在末尾对应的 scratch page 上续写。
- 不要把时间与纸张浪费在重新推导 lecture、recitation 或 problem sets 里学过的事实上，直接引用即可。
- 写 algorithm 时，清楚的英文描述就够，不要求 pseudo-code。但必须论证 correctness，并分析 asymptotic running time。即使没达到要求的 bound，correct 的低效解也有 partial credit。
- 仔细看每题的 instructions。视题目而定，不完整的答案也可能得 partial credit。

## 分值表（Points）

| Problem | Parts | Points |
|---|---|---|
| 0: Information | 2 | 2 |
| 1: Pseudo-Circling | 3 | 3 |
| 2: Number Scrabble | 1 | 17 |
| 3: Limited-Unlimited | 1 | 19 |
| 4: Office Hour Optimization | 1 | 19 |
| Total | | 60 |

`Name:` ＿＿＿＿＿＿＿＿＿＿＿＿　　`School Email:` ＿＿＿＿＿＿＿＿＿＿＿＿

> 原文这张表用的是 0-indexed 编号（0–4），而正文题号用的是 1-indexed（Problem 1–5），两套编号在同一份卷子里并存。此处两处均按原文保留，不作统一（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

**（b）[1 point]** 在每一页顶端写下你的名字。

---

## 用 dynamic programming 解题的总要求

请用 dynamic programming（动态规划）求解下面 (3)、(4)、(5) 三题。务必：定义一组 subproblems（子问题），把 subproblems 之间用 recurrence 关联起来，论证该 relation 是 acyclic 的，给出 base cases（基本情况），由 subproblems 构造出 solution，并分析 running time。correct 但 inefficient 的 dynamic program 会获得可观的 partial credit。

---

## Problem 2. [3 points] Pseudo-Circling（伪多项式圈选）

请通过在下面对应的词上画圈，指出 (3)、(4)、(5) 三题所要求的 running time 是 polynomial（多项式）还是 pseudopolynomial（伪多项式）。即使没有真正解出 (3)、(4)、(5)，也能回答本题。（每题 1 分）

**（a）** Problem 3: Number Scrabble　　Polynomial　／　Pseudopolynomial

**（b）** Problem 4: Limited-Unlimited　　Polynomial　／　Pseudopolynomial

**（c）** Problem 5: Office Hour Optimization　　Polynomial　／　Pseudopolynomial

---

## Problem 3. [17 points] Number Scrabble（数字拼字）

Number Scrabble 是一个单人游戏，在由 $n$ 个正整数组成的 array $T = [t_0,\ldots,t_{n-1}]$ 上进行。另有一份 list $P = \{(p_0, v(p_0)),\ldots,(p_{m-1}, v(p_{m-1}))\}$，含 $m$ 个 unique playable words（唯一可打出的词）：playable word $p_i$ 是一个非空 array，至多含 10 个正整数；$v(p_i)$ 是 $p_i$ 的正整数 value。

游戏目标是找出一个 gameplay $S$——它是 $T$ 的一组 non-overlapping subarrays（互不重叠的子数组，即 substrings）构成的 list，每个都是 playable word——使 $S$ 的总 value 最大，即

```math
\sum_{s \in S} v(s)
```

例如，若

```math
T = [1, 5, 2, 4, 1],\quad P = \{([2], 3),\ ([1], 1),\ ([5,2], 8),\ ([1,2], 12),\ ([1,5], 2)\}
```

则 $S_1 = ([1,5], [2], [1])$、$S_2 = ([1], [5,2], [1])$、$S_3 = ([1], [2], [1])$ 都是合法 gameplay，总 value 分别为 6、10、5。注意 playable word $[1,2]$ 不可能出现在 $T$ 的任何 gameplay 中，因为 $[1,2]$ 不是 $T$ 的 contiguous subarray。

给定 $T$ 与 $P$，描述一个 $O(n + m)$ 时间 algorithm 返回总 value 最大的 gameplay。

---

## Problem 4. [19 points] Limited-Unlimited（有限无限）

给定两个整数集合 $A$ 与 $B$，称整数序列 $S$ 是 $A$ 与 $B$ 的 limited-unlimited sequence（有限-无限序列），若：

- $S$ 中每个整数 $s$ 都出现在 $A$ 或 $B$ 中；
- 若 $s$ 出现在 $A$ 中，则 $s$ 在 $S$ 中至多出现一次（出现在 $B$ 中的整数则可无限次重复）。

给定 target sum $m$ 与两个 disjoint sets（不交集合）$A$、$B$，各含恰好 $n$ 个 distinct positive integers，描述一个 $O(nm)$ 时间 algorithm 判定 $m$ 是否为某个 $A$ 与 $B$ 的 limited-unlimited sequence $S$ 之和，即是否有

```math
m = \sum_{s \in S} s
```

---

## Problem 5. [19 points] Office Hour Optimization（答疑时间优化）

课程 0.660（Algorithms for Introductions）正在举办线上 office hours，帮学生解决三个问题——$a$、$b$、$c$——分别对应三个 breakout rooms（分组讨论室）。TAs 想开发一个 `Sort Bot`，在 office hours 开始时把每位学生有效地分配到某一个 room。假设共有 $3n$ 位学生，每位学生 $i$ 被分到 problem $a$、$b$、$c$ 对应的 room 时，分别有已知的非负整数 benefit（收益）$a_i$、$b_i$、$c_i$。

描述一个 $O(n^3)$ 时间 algorithm，判定能否把这些学生**平均**分配到三个 breakout rooms（即每个 room 各 $n$ 位学生），同时让每位学生都得到 strictly positive（严格为正）的帮助；若可行，返回任何这种分配下学生所得总 benefit 的最大值。注意：分配时不能把某位学生分到会使其 benefit 为零的 room。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 2，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸写更长的解答，但务必在题目所在页写上「Continued on S1」（对应 S2）。原文附 2 张同样格式的草稿页，此处合并记录一次，版面结构按原文保留 S1–S2。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
