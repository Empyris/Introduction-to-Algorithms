<!-- ===== p1 ===== -->

# Recitation 15 · Dynamic Programming（动态规划）

> **来源注**：MIT 6.006 *Introduction to Algorithms*（Spring 2020），**Recitation 15**；Instructors: Erik Demaine, Jason Ku, and Justin Solomon。原件 6 页（第 6 页为 MIT OpenCourseWare 版权页）。页眉 `Recitation 15` 与页码在以下正文中不再重复。
>
> **原件缺陷记录**：Text Justification 的解答在第 6 步「Time」处先写 “work per subproblem: $O(n^2)$”，紧接着得出 $O(n^3)$ —— 若每个 subproblem 的 work 真是 $O(n^2)$，总数应是 $O(n^3)$ 而非 $O(n^3)$ 自洽，但**同一段前面已说明每个 subproblem 只需扫 $j$，即 $O(n)$ work**；此处 $O(n^2)$ 为笔误，应为 $O(n)$。（详见该节末尾标注。）

---

## [section] Dynamic Programming（动态规划总述）

**Dynamic Programming（动态规划）**推广了 Divide and Conquer（分治）型的 recurrence（递归式）：当 subproblem dependencies（子问题依赖）构成一张 **directed acyclic graph（DAG，有向无环图）** 而不是一棵树时，就需要 dynamic programming。它常用于两类问题：

- **optimization problems（最优化问题）** —— 你要最大化或最小化**一个标量值**；
- **counting problems（计数问题）** —— 你要数出**所有可能性的数目**。

用 dynamic programming 解题，按下面这套递归式求解框架走。

### [section] How to Solve a Problem Recursively（SRT BOT 六步法）

1. **Subproblem definition（子问题定义）** —— subproblem $x \in X$
   - 用**参数**的语言说清一个 subproblem 的含义；
   - 常见做法是取输入的**子集**：prefixes（前缀）、suffixes（后缀）、contiguous subsequences（连续子序列）；
   - 另一种常见做法是记录**部分状态**（partial state）：通过递增某些 auxiliary variables（辅助变量）来新增 subproblem。
2. **Relate subproblem solutions recursively（递归地联系子问题解）** —— $x(i) = f(x(j), \dots)$，其中 $j \lt i$（一个或多个）。
3. **Topological order（拓扑序）** —— 论证该 relation 是 acyclic（无环）的，并且 subproblems 构成一个 DAG。
4. **Base cases（基例）** —— 对那些 relation 不适用 / 不成立的（可达的）independent subproblems 直接给出解。
5. **Original problem（原问题）** —— 说明如何由 subproblem 的解算出原问题的解；可能需要用 parent pointers（父指针）来恢复**真正的解**，而不只是目标函数值。
6. **Time analysis（时间分析）** ——
   - 总时间是 $\sum_{x \in X} \text{work}(x)$；若对所有 $x \in X$ 都有 $\text{work}(x) = O(W)$，则为 $|X| \cdot O(W)$；
   - $\text{work}(x)$ 度量的是 relation 中**非递归**的工作量；把递归调用视为花 $O(1)$ 时间。

---

<!-- ===== p2 ===== -->

## [section] Implementation（两种实现方式）

各 subproblem 选定、依赖 DAG 找到之后，有两种主要的求解方式。二者在功能上等价，但实现方式不同。

- **top down（自顶向下）** 从 roots（入度为 0 的顶点）出发评估递归。每次递归调用**结束时**把算出的 subproblem 解放进 memo（备忘），而每次递归调用**开始时**先查 memo，看这个 subproblem 是否已经解过。
- **bottom up（自底向上）** 按 subproblem 依赖 DAG 的 topological sort order 逐个计算 subproblem，同样把每个 subproblem 的解记进 memo，供后面的 subproblem 使用。通常设计 subproblem 时会令拓扑序**显而易见**，特别是在 subproblem 只依赖参数更小的 subproblem 时 —— 所以一般不必真去跑一次 DFS 求这个序。

Top down 是**递归视角**，bottom up 是**把递归展开**。两种实现都正确，都很常用。两者都会用 **memoization（记忆化）**来复用此前 subproblem 的计算结果。虽然习惯上把所有求值过的 subproblem 都 memoize，但**往往可以只记更少的 subproblem** —— 特别是当 subproblems 呈 “rounds”（轮次）形式出现时。

我们常常不只想要那个被优化的值，还想返回**导致最优值的那条 subproblem 路径**。要重建答案，除了目标值之外还需维护 auxiliary information（辅助信息）：可以沿目标值一起维护 parent pointers，指向当前 subproblem 的解所依赖的那个 / 那些 subproblem。这与最短路问题里维护 parent pointers 完全类似。

---

## [section] Exercise: Simplified Blackjack（简化版二十一点）

定义玩家与庄家之间的简化版 blackjack。一副牌是 $n$ 张牌的有序序列 $D = (c_1, \dots, c_n)$，每张牌 $c_i$ 是 $1$ 到 $10$（含）之间的整数（与真实 blackjack 不同，A 一律算作 1）。Blackjack 按 round（轮）进行。一轮中，庄家先从牌堆顶抓两张牌（最初是 $c_1$ 与 $c_2$），然后玩家抓接下来的两张（最初是 $c_3$ 与 $c_4$），之后玩家可以选择**再抓或不抓**一张牌（这一动作叫 **hit**）。

若玩家手牌的值（即本轮玩家所抓牌之和）$\le 21$ 且**大于**庄家手牌的值，玩家赢下这一轮；否则玩家输掉这一轮。当某一轮结束时牌堆里剩余牌数少于 5 张，游戏结束。

给定一副已知顺序的 $n$ 张牌，描述一个 $O(n)$ 时间的算法，求出用这副牌玩 simplified blackjack 时玩家**最多能赢多少轮**。

---

<!-- ===== p3 ===== -->

### [solution] Solution

**1. Subproblems** —— 选 suffixes（后缀）作为 subproblem：

```math
x(i) : \text{用牌 } (c_i, \dots, c_n) \text{ 玩 blackjack，玩家最多能赢的轮数}
```

**2. Relate** —— guess（猜）玩家是否 hit：

- 庄家的手牌值永远是 $c_i + c_{i+1}$；
- 玩家的手牌值将是下面两者之一：
  - $c_{i+2} + c_{i+3}$（不 hit，本轮用掉 4 张牌），或
  - $c_{i+2} + c_{i+3} + c_{i+4}$（hit，本轮用掉 5 张牌）；
- 令 $w(d, p)$ 表示在庄家手牌值 $d$、玩家手牌值 $p$ 时本轮的结果：
  - 玩家赢：$w(d, p) = 1$，当 $d \lt p \le 21$；
  - 玩家输：$w(d, p) = 0$，其余情形（即 $p \le d$ 或 $21 \lt p$）。

于是

```math
x(i) = \max\left\{
\begin{array}{l}
w(c_i + c_{i+1},\ c_{i+2} + c_{i+3}) + x(i + 4),\\
w(c_i + c_{i+1},\ c_{i+2} + c_{i+3} + c_{i+4}) + x(i + 5)
\end{array}
\right\}
```

适用条件：$n - (i - 1) \ge 5$，即 $i \le n - 4$。

**3. Topo** —— subproblem $x(i)$ 只依赖**严格更大**的 $i$，因此无环。

**4. Base** ——

```math
x(n - 3) = x(n - 2) = x(n - 1) = x(n) = x(n + 1) = 0
```

（剩余牌已不够再打一轮。）

**5. Original** —— 对 $i \in \{1, \dots, n + 1\}$ 求出 $x(i)$，可用递归 top down 或迭代 bottom up。$x(1)$ 就是用整副牌玩时玩家最多能赢的轮数。

**6. Time** ——

- subproblem 个数：$n + 1$；
- 每个 subproblem 的工作量：$O(1)$；
- 总运行时间：$O(n)$。

---

<!-- ===== p4 ===== -->

## [section] Exercise: Text Justification（文本对齐）

Text Justification 问题：把 $n$ 个以空格分隔的单词排进一个宽度恒为 $s$ 的列中（即分行），使单词之间的 white-space（空白）总量最小。每个单词可用其宽度 $w_i \lt s$ 表示。最小化一行中空白的好办法是最小化该行的 **badness（恶劣度）**。假设一行包含从 $w_i$ 到 $w_j$ 的单词，则该行的 badness 定义为

```math
b(i, j) = \left(s - (w_i + \dots + w_j)\right)^3 \quad\text{若 } s \gt (w_i + \dots + w_j)
```

```math
b(i, j) = \infty \quad\text{其余情形}
```

一个好的 text justification 就是把单词划分为若干行，使**所有行的 badness 之和**最小。三次方会严厉惩罚一行中过大的空白。

Microsoft Word 用的是**贪心**对齐算法：一行里尽量塞进尽可能多的单词，塞不下再换行。这种算法会造出一些非常糟糕的行。相比之下，LaTeX 用 dynamic programming 来排版，最小化上述空白度量。

**要求**：描述一个 $O(n^2)$ 算法，把 $n$ 个单词排进宽度为 $s$ 的列，使所有行的 badness 之和最小。

---

### [solution] Solution（第一版：先给 $O(n^3)$）

**1. Subproblems** —— 选 suffixes 作为 subproblem：

```math
x(i) : \text{把单词 } w_i \text{ 到 } w_{n-1} \text{ 排好所需的最小 badness 总和}
```

**2. Relate** —— 第一行必在某处断开，因此枚举所有可能：

```math
x(i) = \min_{i \le j \lt n} \left\{ b(i, j) + x(j + 1) \right\}
```

**3. Topo** —— $x(i)$ 只依赖严格更大的 $i$，无环。

**4. Base** —— $x(n) = 0$（排零个单词的 badness 为 0）。

**5. Original** —— 用递归 top down 或迭代 bottom up 求解；原问题的解是 $x(0)$；存 parent pointers 以重建换行位置。

**6. Time** ——

- subproblem 个数：$O(n)$；
- 每个 subproblem 的工作量：$O(n)$（要枚举 $j$，且每次算 $b(i,j)$ 还要累加）；
- 总运行时间：$O(n^3)$。

> **原件笔误**：原文此处的 “work per subproblem” 印作 $O(n^2)$，与紧邻的 $O(n^3)$ 总数及上文枚举 $j$ 的做法不一致；应为 $O(n)$。

---

<!-- ===== p5 ===== -->

### [section] Optimization（优化到 $O(n^2)$）

**能否做得更好？**

- 计算 badness $b(i, j)$ 本来可能花**线性**时间！
- 如果我们能**预计算**并记住每个 $b(i, j)$，使之 $O(1)$ 取得，那么：
  - 每个 subproblem 的工作量：$O(n)$；
  - 总运行时间：$O(n^2)$。

**用 dynamic programming 在 $O(n^2)$ 内预计算所有 $b(i, j)$**：

**1. Subproblems**

```math
x(i, j) : \text{单词 } w_i \text{ 到 } w_j \text{ 的长度之和}
```

**2. Relate**

```math
x(i, j) = \sum_{k=i}^{j} w_k \quad\text{（直接用这个式子要花 } O(j - i) \text{，太慢）}
```

```math
x(i, j) = x(i, j - 1) + w_j \quad\text{（}O(1)\text{ 时间算出，更快）}
```

**3. Topo** —— $x(i, j)$ 只依赖严格更小的 $j - i$，因此无环。

**4. Base** —— $x(i, i) = w_i$，对所有 $0 \le i \lt n$（只有一个单词）。

**5. Original** —— 用递归 top down 或迭代 bottom up 求解；然后每个 $b(i, j) = (s - x(i, j))^3$ 可 $O(1)$ 算出。

**6. Time** ——

- subproblem 个数：$O(n^2)$；
- 每个 subproblem 的工作量：$O(1)$；
- 总运行时间：$O(n^2)$。

> **原件边界问题**：题面定义 $b(i,j)$ 在 $s \gt (w_i + \dots + w_j)$ 时有限，等号情形（该行刚好填满）被判为 $\infty$。而「刚好填满」显然应该是 badness $= 0$ 的最好情形，因此在 $s = \sum w$ 时按原式会**误判为不可行**。译文照原文保留，做题时请按 $s \ge \sum w$ 理解。
