# 6.006 Solution: Quiz 3（第三次小测·解答）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 60 分钟，满分 60 分。不要在任何一题上停留太久。先浏览全部题目，再按最能推进的顺序动手。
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

> 原表用 0-indexed 编号（0–4），正文题号用 1-indexed（Problem 1–5），两套编号在同一份卷子里并存；两处均按原文保留（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

> **Solution：** OK！

**（b）[1 point]** 在每一页顶端写下你的名字。

> **Solution：** OK！

---

## 用 dynamic programming 解题的总要求

请用 dynamic programming 求解下面 (3)、(4)、(5) 三题。务必：定义一组 subproblems，把 subproblems 用 recurrence 关联，论证该 relation 是 acyclic 的，给出 base cases，由 subproblems 构造 solution，并分析 running time。correct 但 inefficient 的 dynamic program 会获得可观的 partial credit。

---

## Problem 2. [3 points] Pseudo-Circling（伪多项式圈选）

请通过圈出对应的词，指出 (3)、(4)、(5) 三题所要求的 running time 是 polynomial 还是 pseudopolynomial。即使没有真正解出这三题也能回答。（每题 1 分）

**（a）** Problem 3: Number Scrabble　　Polynomial　／　Pseudopolynomial

> **Solution：** Polynomial（多项式）

**（b）** Problem 4: Limited-Unlimited　　Polynomial　／　Pseudopolynomial

> **Solution：** Pseudopolynomial（伪多项式）

**（c）** Problem 5: Office Hour Optimization　　Polynomial　／　Pseudopolynomial

> **Solution：** Polynomial（多项式）

---

## Problem 3. [17 points] Number Scrabble（数字拼字）

Number Scrabble 是一个单人游戏，在由 $n$ 个正整数组成的 array $T = [t_0,\ldots,t_{n-1}]$ 上进行。另有一份 list $P = \{(p_0, v(p_0)),\ldots,(p_{m-1}, v(p_{m-1}))\}$，含 $m$ 个 unique playable words：playable word $p_i$ 是一个非空 array，至多含 10 个正整数；$v(p_i)$ 是 $p_i$ 的正整数 value。

游戏目标是找出 gameplay $S$——$T$ 的一组 non-overlapping subarrays（即 substrings）构成的 list，每个都是 playable word——使总 value 最大，即

```math
\sum_{s \in S} v(s)
```

例如，若

```math
T = [1, 5, 2, 4, 1],\quad P = \{([2], 3),\ ([1], 1),\ ([5,2], 8),\ ([1,2], 12),\ ([1,5], 2)\}
```

则 $S_1 = ([1,5], [2], [1])$、$S_2 = ([1], [5,2], [1])$、$S_3 = ([1], [2], [1])$ 都是合法 gameplay，总 value 分别为 6、10、5。注意 playable word $[1,2]$ 不可能出现在 $T$ 的任何 gameplay 中，因为 $[1,2]$ 不是 $T$ 的 contiguous subarray。给定 $T$ 与 $P$，描述一个 $O(n+m)$ 时间 algorithm 返回总 value 最大的 gameplay。

> **Solution：** 解题的关键之一是能判定「某个至多含 10 个正整数的 array 是否为 playable word」。建一个空 hash table $D$，把每个 $p_i$（$i \in \{0,\ldots,m-1\}$）插入 $D$，映射到它的 value $v(p_i)$。每次 hash table 插入是 expected 常数时间（每个 $p_i$ 大小恒定），故构造 $D$ 用 expected $O(m)$。然后用 dynamic programming 解题。
>
> **1. Subproblems**
> - $x(i)$：suffix $T[i:]$ 上任意 gameplay 的最大总 value，$i \in \{0,\ldots,n\}$。
>
> **2. Relate**
> - 最左的 playable word 要么以 $t_i$ 开头，要么不以 $t_i$ 开头。
> - 若以 $t_i$ 开头，该 word 的长度可以是 $\{1,\ldots,10\}$ 中的任意值（Guess！）。
>
> ```math
> x(i) = \max\Bigl\{\, x(i+1) \,\Bigr\} \cup \Bigl\{\, D[T[i:i+j]] + x(i+j) \ \Big|\ j \in \{0,\ldots,10\},\ i+j \le n,\ T[i:i+j] \in D \,\Bigr\}
> ```
>
> **3. Topo**
> - $x(i)$ 只依赖 $i$ 严格更大的 subproblems，故 acyclic。
>
> **4. Base**
> - $x(n) = 0$（空 gameplay 的价值为 0）。
>
> **5. Original**
> - 用 recursive top down 或 iterative bottom up 解 subproblems。
> - $x(0)$ 就是 $T$ 上任意 gameplay 的最大 value。
> - 存 parent pointers 以还原一个 optimal gameplay。
>
> **6. Time**
> - 子问题个数：$n + 1 = O(n)$。
> - 每个 subproblem 工作量：expected $O(1)$。
> - 加上 hash table 构造，总计 expected $O(n + m)$。

---

## Problem 4. [19 points] Limited-Unlimited（有限无限）

给定两个整数集合 $A$ 与 $B$，称整数序列 $S$ 是 $A$ 与 $B$ 的 limited-unlimited sequence，若 $S$ 中每个整数 $s$ 都出现在 $A$ 或 $B$ 中，且若 $s$ 出现在 $A$ 中则 $s$ 在 $S$ 中至多出现一次（出现在 $B$ 中的整数可无限次重复）。给定 target sum $m$ 与两个 disjoint sets $A$、$B$，各含恰好 $n$ 个 distinct positive integers，描述一个 $O(nm)$ 时间 algorithm 判定 $m$ 是否为某个 limited-unlimited sequence $S$ 之和。

> **Solution：**
>
> **1. Subproblems**
> - 先固定 $A = (a_0,\ldots,a_{n-1})$ 与 $B = (b_0,\ldots,b_{n-1})$ 的任意一个顺序。
> - $x_A(i,k)$：Boolean，表示 $k$ 是否为 suffix $A[i:]$ 的某个 subset（不重复取）之和。
> - $x_B(i,k)$：Boolean，表示 $k$ 是否为 suffix $B[i:]$ 的某个 subset（允许重复取）之和。
> - 其中 $i \in \{0,\ldots,n\}$，$k \in \{0,\ldots,m\}$。
>
> **2. Relate**
> - 要么把 $a_i$ 用一次，要么不用（不能再用第二次）：
>
> ```math
> x_A(i,k) = \bigvee
> \begin{cases}
> x_A(i+1,\ k - a_i) & \text{if } a_i \le k \\
> x_A(i+1,\ k) & \text{always}
> \end{cases}
> ```
>
> - 要么把 $b_i$ 用一次，要么不用（但可以再用）：
>
> ```math
> x_B(i,k) = \bigvee
> \begin{cases}
> x_B(i,\ k - b_i) & \text{if } b_i \le k \\
> x_B(i+1,\ k) & \text{always}
> \end{cases}
> ```
>
> > 原 PDF 第二个 recurrence 印作 $x_B(i, k - b_j)$，按其语义应为 $b_i$（†）。
>
> **3. Topo**
> - subproblems $x_A(i,k)$ 与 $x_B(i,k)$ 只依赖 $i$ 更大、$k$ 更小的 subproblems，故 acyclic。
>
> > 原文写作「只依赖严格更小的 $k - i$」；按其实际依赖关系（$i$ 增、$k$ 减）应以「$i$ 更大且 $k$ 更小」表述（†）。
>
> **4. Base**
> - $x_s(i,0) = \mathrm{True}$，对 $s \in \{A,B\}$、$i \in \{0,\ldots,n\}$（总能凑出零和）。
> - $x_s(n,k) = \mathrm{False}$，对 $s \in \{A,B\}$、$k \in \{1,\ldots,m\}$（无法凑出正和）。
>
> **5. Original**
> - 用 recursive top down 或 iterative bottom up 解 subproblems。
> - 原问题问的是「$A$ 的一个 subset 与 $B$ 的一个可重复 subset 之和是否为 $m$」，即
>
> ```math
> \bigvee_{k=0}^{m} \Bigl( x_A(0,k) \wedge x_B(0,\ m-k) \Bigr)
> ```
>
> **6. Time**
> - 子问题个数：$(n+1)(m+1) = O(nm)$。
> - 每个 subproblem 工作量：$O(1)$。
> - 原问题合并花 $O(m)$。
> - 总 running time $O(nm)$。

---

## Problem 5. [19 points] Office Hour Optimization（答疑时间优化）

课程 0.660 正举办线上 office hours，帮学生解决三个问题——$a$、$b$、$c$——分别对应三个 breakout rooms。TAs 想开发一个 `Sort Bot`，在 office hours 开始时把每位学生有效地分配到某一个 room。假设共有 $3n$ 位学生，每位学生 $i$ 被分到 problem $a$、$b$、$c$ 对应 room 时，分别有已知的非负整数 benefit $a_i$、$b_i$、$c_i$。

描述一个 $O(n^3)$ 时间 algorithm，判定能否把学生**平均**分配到三个 rooms（每个 room 各 $n$ 位），同时让每位学生都得到 strictly positive 的帮助；若可行，返回任何这种分配下学生总 benefit 的最大值。注意：不能把某位学生分到会使其 benefit 为零的 room。

> **Solution：**
>
> **1. Subproblems**
> - 令学生为 $i \in \{1,\ldots,3n\}$。
> - $x(i,j,k)$：把学生 $\{1,\ldots,i+j+k\}$ 分配到 breakout rooms 的最大 benefit，其中 $i$ 人到 room $a$、$j$ 人到 room $b$、$k$ 人到 room $c$，且每位学生都被分到 strictly positive benefit 的 room（若不存在这样的分配则等于 $-\infty$）。
> - 其中 $i,j,k \in \{0,\ldots,n\}$。
>
> **2. Relate**
> - 必须把学生 $i+j+k$ 分到某个 room（Guess！）。
>
> ```math
> x(i,j,k) = \max
> \begin{cases}
> a_{i+j+k} + x(i-1,\ j,\ k) & \text{if } i > 0 \text{ and } a_{i+j+k} > 0 \\
> b_{i+j+k} + x(i,\ j-1,\ k) & \text{if } j > 0 \text{ and } b_{i+j+k} > 0 \\
> c_{i+j+k} + x(i,\ j,\ k-1) & \text{if } k > 0 \text{ and } c_{i+j+k} > 0
> \end{cases}
> ```
>
> **3. Topo**
> - subproblem $x(i,j,k)$ 只依赖严格更小的 $i+j+k$，故 acyclic。
>
> **4. Base**
> - $x(0,0,0) = 0$（不分配任何学生，benefit 为零）。
>
> **5. Original**
> - 用 recursive top down 或 iterative bottom up 解 subproblems。
> - $x(n,n,n)$ 就是把全部学生平均分到 rooms 的最大 benefit。
>
> **6. Time**
> - 子问题个数：$(n+1)^3 = O(n^3)$。
> - 每个 subproblem 工作量：$O(1)$。
> - 总 running time $O(n^3)$。

---

## Scratch Paper（草稿页）与常见错误汇总

> SCRATCH PAPER 1 —— 2，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸续写，但务必在题目所在页写上「Continued on S1」（对应 S2）。原文的常见错误汇总在 S1 页，此处按题归并保留。

**Problem 3：Number Scrabble**

- 没有检查 $T$ 的 substrings 是否为 playable；
- 写出的 relation 假设 gameplay 必须包含 $T$ 中的每一个数字；
- running time 里没有算上读取 $P$ 的时间；
- 没有用 parent pointers 返回一个 gameplay。

**Problem 4：Limited-Unlimited**

- 不允许 $B$ 中的整数被使用多次；
- 试图存储或维护一个任意 subset（状态可能指数级）。

**Problem 5：Office Hour Optimization**

- subproblems 表述不清（没有指明 suffix / prefix 等）；
- 定义了 $O(n^4)$ 个 subproblems，却没有论证只需 $O(n^3)$；
- 允许某个 room 超过 $n$ 位学生，或把学生分到没有 benefit 的 room；
- 子问题个数是 pseudopolynomial 量级却输出 Boolean（本题必须对 $n$ 是 polynomial 的）；
- 对一个 OR 取 maximum。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
