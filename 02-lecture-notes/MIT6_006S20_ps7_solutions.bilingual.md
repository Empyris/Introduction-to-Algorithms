<!-- ===== p1 ===== -->

# Problem Set 7（第 7 次习题）· Solutions（解答）

> **来源注**：MIT 6.006 *Introduction to Algorithms*（Spring 2020），**Problem Set 7 官方解答**；Instructors: Erik Demaine, Jason Ku, and Justin Solomon。原件 10 页（第 10 页为 MIT OpenCourseWare 版权页）。以下页眉 `Problem Set 7` 与页脚版权信息不再重复。
>
> **原件缺陷记录**：Problem 7-4 的 base case 写作 $i \in \{1, \ldots, 2n\}$，而 subproblem 定义域是 $i \in \{0, \ldots, 2n-1\}$；两者模 $2n$ 等价，但下标集不一致（详见该题第 4 步 †）。Problem 7-5 的 Python 代码在 PDF 文本层丢失缩进，本译文按语义重建并逐处标注（详见该题代码块前说明）。其余未发现数学错误。

---

## [section] 提交要求（原文前言）

请在提供的 $\LaTeX$ 与 Python 模板中写解答。目标是**简洁**：绕来绕去、晦涩难懂的描述即使正确也可能拿低分。

**以下每道题都必须用 dynamic programming（动态规划）解。** 对每题都要：定义一组 subproblems、递归地给出 subproblem 之间的关系、论证该 relation 是 acyclic（无环）的、给出 base cases、由 subproblems 构造原问题的解、分析 running time。正确但低效的 dynamic program 会得到相当多的部分分。

---

## [problem] Problem 7-1. [15 points] Effective Campaigning（有效竞选）

众议员 Zena Torr 与参议员 Kong Grossman 在激烈的总统初选中对决：共 $n$ 场逐州一对一较量，每天一场，连续 $n$ 天。第 $i$ 个州有已知的正整数 delegate count（代表数）$d_i$，以及一个**预期**代表数 $z_i \lt d_i$——若她不采取任何额外行动，就只能拿到 $z_i$。

总代表数

```math
D = \sum_{i} d_i
```

她至少需要 $\lfloor D/2 \rfloor + 1$ 个代表才能赢。不幸的是，由于

```math
\sum_i z_i \lt \lfloor D/2 \rfloor + 1
```

她预计会输，所以必须行动。她有一支高效但人手有限的竞选团队：**每天至多在一个州**开展竞选。若团队在第 $i$ 天竞选，则赢下该州全部 $d_i$ 个代表；但之后**连续两天**不能开展任何竞选（需要时间转移）。

描述一个 $O(n)$ 时间的 algorithm，判断她是否可能赢下初选。

> **[solution]** 这是一道**带冷却期的最大权选择**问题。冷却期长度为 2（选第 $i$ 天，则第 $i+1$、$i+2$ 天不能选），用 suffixed DP 一步解决。

### 1. Subproblems（子问题）

- $x(i)$：在州 $i$ 到 $n$ 中，Torr 能赢得的**最大代表数**，其中「第 $i$ 天可以竞选」。
- 对 $i \in \{1, \ldots, n+1\}$。

> 参数 $i$ 的含义是「从第 $i$ 天开始、且第 $i$ 天没有被冷却期封锁」。把「可以竞选」写进状态，是为了让冷却期的信息只通过参数传递，而不用额外记住「上两天是否竞选过」——这正是 suffix DP 的省状态之处。

### 2. Relate（递归关系）

第 $i$ 天**要么竞选、要么不竞选**，猜一个：

- **若竞选**：拿到 $d_i$，但第 $i+1$、$i+2$ 天都不能竞选。这两天既然不能竞选，就只能拿预期值 $z_{i+1}$、$z_{i+2}$（若存在）；从第 $i+3$ 天起恢复正常，贡献 $x(i+3)$。
- **若不竞选**：只拿 $z_i$，第 $i+1$ 天不受限制，贡献 $x(i+1)$。

于是

```math
x(i) = \max\{\, d_i + z_{i+1} + z_{i+2} + x(i+3),\ \ z_i + x(i+1) \,\}
```

其中越界的 $z$ 项按 0 处理。

> 这里把「冷却两天」展开成两个显式的 $z$ 项，而不是写成 $x(i+1)$ 再递归——因为一旦竞选，$x(i+1)$ 的语义（第 $i+1$ 天可以竞选）就不成立了。展开是保持状态语义正确的关键一步。

### 3. Topo（拓扑序）

$x(i)$ 只依赖下标**严格更大**的 subproblems（$i+1$、$i+3$），所以依赖关系无环，可以按 $i = n, n-1, \ldots, 1$ 自底向上计算。

### 4. Base（基例）

- $x(n+1) = 0$：没有州可赢了。
- $x(n) = d_n$：最后一天若能竞选，当然去竞选（因为 $d_n \gt z_n$）。
- $x(n-1) = \max\{d_{n-1} + z_n,\ z_{n-1} + d_n\}$：最后两天只能选一天竞选；选哪天由两个候选值比较决定。

> 基例不是随手写的：$x(n)$ 与 $x(n-1)$ 若硬套递推，会引用 $z_{n+1}, z_{n+2}, x(n+2)$ 这些越界项。直接把边界情形写死，比在递推里塞一堆哨兵更清楚。

### 5. Original（原问题）

用递归 top-down 或迭代 bottom-up 求出所有 subproblems。返回

```math
x(1) \ge \lfloor D/2 \rfloor + 1
```

（她能取得的最大代表数至少达到获胜线。）

> 注意题目只问「是否可能赢」，不需要恢复竞选方案；若要恢复，按递推的两个分支存 parent pointer 即可。

### 6. Time（时间）

- subproblem 数量：$n+1$；
- 每个 subproblem 的工作量：$O(1)$（两次取 max、常数次加法）；
- 总时间

```math
O(n)
```

### Rubric（评分细则，PS7 所有理论题通用）

| 项 | 分值 |
|---|---|
| S：正确的 subproblem 描述 | 3 |
| R：正确的递归关系 | 3 |
| T：说明 relation 无环 | 1 |
| B：正确的 base cases（用 subproblems 表述） | 1 |
| O：正确的 original solution（用 subproblems 表述） | 1 |
| T：正确的运行时间分析 | 2 |
| 正确的 dynamic program 且高效（达到要求界） | 4 |
| 部分分 | 可给 |

---

<!-- ===== p2-p3 ===== -->

## [problem] Problem 7-2. [15 points] Caged Cats（关猫入笼）

Ting Kiger 是个古怪的人，养了 $n$ 只宠物虎和 $n^2$ 个笼子。

- 每只虎 $i$ 有已知的正整数年龄 $a_i$ 与体型 $s_i$（年龄、体型均两两不同）。
- 每个笼子 $j$ 有已知的正整数容量 $c_j$，以及与 Ting 卧室的距离 $d_j$（容量、距离均两两不同）。

Ting 要给每只虎分配**一个专属笼子**。

- Ting 偏爱年长的虎，想让它们睡得离卧室更近：任意两只虎 $x, y$，若 $a_x \lt a_y$，则它们被分到的笼子 $X, Y$ 必须满足 $d_Y \lt d_X$。
- 虎 $i$ 放进笼子 $c_j$ 时，若 $s_i \gt c_j$，会产生 $s_i - c_j$ 的 **discomfort（不适）**；若 $s_i \le c_j$，不适为 0。

描述一个 $O(n^3)$ 时间的 algorithm，在满足「偏爱年长者」的前提下，最小化总不适。

> **[solution]** 先看清「偏爱年长者」这条约束的真正含义：它把二维匹配问题压成**沿两条有序序列的顺序匹配**。

### 第 0 步：把约束翻译成「顺序匹配」

把虎按年龄**递减**排成序列 $T$，把笼子按距离**递增**排成序列 $C$。

- $T$ 中越靠前的虎越年长；$C$ 中越靠前的笼子离家越近。
- 「$a_x \lt a_y \Rightarrow d_Y \lt d_X$」等价于：**越年长的虎，分到的笼子越靠前**。
- 因此，把 $T$ 依次匹配到 $C$ 的一个 **subsequence（子序列）** 上，就自动满足约束；反之，任何合法分配都对应这样一个子序列匹配（多出来的 $n^2 - n$ 个笼子空着）。

排序代价：

```math
O(n \log n) \text{（虎）} + O(n^2 \log n) \text{（笼子）}
```

远小于目标的 $O(n^3)$，可以忽略。

> 为什么是 subsequence 而不是 prefix？因为可以**跳过**某些笼子（让它空着），但一旦跳过就不能回头——这正是 subsequence 的语义，也是 DP 里「guess 是否匹配当前笼子」的来源。

### 1. Subproblems（子问题）

- $x(i, j)$：把虎 $T[i:]$ 匹配到笼子 $C[j:]$ 的某个子序列时，能取得的**最小总不适**。
- 对 $i \in \{0, \ldots, n\}$、$j \in \{0, \ldots, n^2\}$。

### 2. Relate（递归关系）

看**当前这只虎** $T[i]$ 与**当前这个笼子** $C[j]$：匹配，还是不匹配？猜一个。

- **匹配**：付出不适 $d(i, j)$，然后两只指针都前进：$x(i+1, j+1)$。
- **不匹配**：笼子 $C[j]$ 空着，虎的指针不动：$x(i, j+1)$。

其中单次匹配的不适为

```math
d(i, j) = \begin{cases} s_i - c_j, & s_i \gt c_j \\ 0, & s_i \le c_j \end{cases}
```

于是

```math
x(i, j) = \min\{\, d(i, j) + x(i+1, j+1),\ \ x(i, j+1) \,\}
```

> 关键细节：**不匹配时不能让虎指针前进**——虎必须被安置，不能跳过。只有笼子可以被跳过。这条不对称性决定了递推的形状。若两个分支都允许前进，就会允许「有虎没笼」，违反题意。

### 3. Topo（拓扑序）

$x(i, j)$ 只依赖 $j$ 严格更大的 subproblems（$j+1$），所以按 $j = n^2, n^2 - 1, \ldots, 0$ 逆序计算即可，无环。

### 4. Base（基例）

- $x(n, j) = 0$：所有虎都安置完毕，不再产生不适。
- $x(i, n^2) = \infty$，对 $i \gt 0$：笼子用完但还有虎没安置——不可行，记为无穷大。

> 第二个 base 必须显式写 $\infty$（而不是 0）：它代表**不可行状态**，让 $\min$ 自动排除这条分支。若写成 0，DP 会认为「虎没笼子也没代价」，给出错误答案。

### 5. Original（原问题）

- 用递归 top-down 或迭代 bottom-up 求全部 subproblems；
- $x(0, 0)$ 就是把全部虎匹配完的最小总不适；
- 若要恢复具体分配，存 parent pointers 回溯。

### 6. Time（时间）

- subproblem 数量：

```math
(n+1)(n^2+1) = O(n^3)
```

- 每个 subproblem 的工作量：$O(1)$（一次比较、一次加法、一次 min）；
- 总时间

```math
O(n^3)
```

---

<!-- ===== p4 ===== -->

## [problem] Problem 7-3. [15 points] Odd Paths（奇数权路径）

给定带权有向无环图 $G = (V, E, w)$（整数权）与两个顶点 $s, t \in V$，描述一个 **linear-time（线性时间）** algorithm，求从 $s$ 到 $t$、**权为奇数**的路径条数。可以假设单个 machine word（机器字）足够容纳算法中计算出的任意整数。

> **[solution]** 只需要**奇偶性**，不需要具体权值。把每个顶点的状态扩成「偶 / 奇」两格。

### 1. Subproblems（子问题）

- $x(v, i)$：从 $s$ 到 $v$、权值的奇偶性为 $i$ 的路径条数；$i = 0$ 表示偶，$i = 1$ 表示奇。
- 对全部 $v \in V$ 与 $i \in \{0, 1\}$。

### 2. Relate（递归关系）

**观察**：到 $v$ 的奇权路径，只能来自「到某个前驱 $u$ 的偶权路径 + 一条奇权边」；偶权路径同理。也就是说，**边的奇偶性决定前驱路径该取哪一格**。

形式化：设 $p(i)$ 为整数 $i$ 的奇偶性，即 $i$ 为偶时 $p(i) = 0$，为奇时 $p(i) = 1$。则

```math
x(v, i) = \sum_{u \in \mathrm{Adj}^{-}(v)} x\bigl(u,\ p(w(u, v) + i)\bigr)
```

> 为什么是 $w + i$ 而不是 $w - i$？因为要凑出总奇偶 $i$：若 $s \to u$ 的权奇偶为 $j$，则 $j + w \equiv i \pmod 2$，即 $j \equiv i - w \equiv i + w \pmod 2$。模 2 下加减相同，所以两种写法等价，用加号更省事。

### 3. Topo（拓扑序）

$x(v, i)$ 只依赖在 $G$ 的 topological order 中**更早**出现的顶点 $u$ 的 subproblems，所以依赖关系无环。按 topological order 正序计算即可。

### 4. Base（基例）

- $x(s, 0) = 1$：从 $s$ 到 $s$ 的零条边路径，权和为 0（偶）；
- $x(s, 1) = 0$：不存在从 $s$ 到 $s$ 的奇权路径（$G$ 是 DAG，没有非空回路回到 $s$）；
- 对其他任何满足 $\mathrm{Adj}^{-}(v) = \emptyset$ 的 $v$：$x(v, 0) = x(v, 1) = 0$。

> 第三条是「没有前驱就没有路径」的直接编码。它与第一条并不冲突：$s$ 也可能有非空入边集，但空路径让 $x(s,0)=1$ 优先。

### 5. Original（原问题）

答案是

```math
x(t, 1)
```

即从 $s$ 到 $t$、权为奇数的路径数。

### 6. Time（时间）

- subproblem 数量：$2|V|$；
- 每个 $x(v, i)$ 的工作量：$O(\deg^{-}(v))$，即遍历 $v$ 的全部入边；
- 总工作量

```math
O\Bigl(2 \sum_{v \in V} \deg^{-}(v)\Bigr) = O(|V| + |E|)
```

即对图规模线性。

> 题目允许「单个 machine word 装下任意整数」，是为了让大整数的加法/求和按 $O(1)$ 计。否则路径条数可能指数增长，需要额外付大整数运算的代价。

---

<!-- ===== p5-p6 ===== -->

## [problem] Problem 7-4. [15 points] Pizza Partitioning（披萨分割）

Liza Pover 和小弟 Lie Pover 要分一张圆形披萨。披萨被沿半径切成 $2n$ 块相等的扇形，切线的角度为

```math
\alpha_i = i\pi/n, \quad i \in \{0, 1, \ldots, 2n\}
```

其中 $\alpha_0 = \alpha_{2n}$。第 $i$ 块（角度 $\alpha_i$ 到 $\alpha_{i+1}$ 之间）有已知的整数 tastiness（美味值）$t_i$（可能为负）。为了对小弟「公平」，Liza 制定如下吃法：

- 两人轮流选披萨块，**Liza 先选**。
- 若只剩一块，当前选择者吃掉它，结束。
- 否则当前选择者执行：
  - 角度 $\alpha_i$ 是 **proper（恰当的）**，当且仅当在过圆心、角度为 $\alpha_i$ 的直线两侧**各至少有一块**未吃的披萨；
  - 选择者任选一个 proper 的 $i \in \{1, \ldots, 2n\}$，然后沿逆时针方向，从角度 $\alpha_i$ 到 $\alpha_i + \pi$ **吃掉该半圆内所有未吃的块**；
  - 吃完后，轮到另一人，继续。

Liza 想最大化自己吃到的总美味值。描述一个 $O(n^3)$ 时间的 algorithm，求她通过这套选法**能保证**拿到的最大总美味值。

> **[solution]** 两个观察把问题压成区间 DP：**未吃的块永远是循环连续的**；**半圆是固定的 $\pi$**，所以一次吃掉的块数由区间长度唯一决定。

### 第 0 步：未吃块保持循环连续

每次吃掉的是一段**半平面**（角度 $\alpha_i$ 到 $\alpha_i + \pi$）内的所有未吃块。「从圆盘里挖掉一个半平面」是 **convex operation（凸操作）**：剩下的部分仍是圆盘的一部分，且未吃块在圆周上依然连成一段**循环连续**的弧。

于是可以用 **cyclic subarray（循环子数组）** 作为 subproblem：只需记录起点与长度。

### 第 1 步：预处理区间美味值

令 $v(i, j)$ 表示从角度 $\alpha_i$ 起、逆时针方向 $j$ 块的**总美味值**：

```math
v(i, j) = \sum_{k=0}^{j-1} t_{(i+k) \bmod 2n}
```

其中下标模 $2n$，$i \in \{0, \ldots, 2n-1\}$、$j \in \{0, \ldots, n\}$。

这样的 $v(i, j)$ 有 $O(n^2)$ 个，每个可以朴素地在 $O(n)$ 时间内算出，总计 $O(n^3)$。也可以用 dynamic programming 在 $O(n^2)$ 内算完（$v(i,j) = v(i, j-1) + t_{(i+j-1) \bmod 2n}$），但朴素做法已经满足题目要求的 $O(n^3)$，不必优化。

> 为什么 $j$ 只到 $n$？第一次选择后，半圆最多吃掉 $n$ 块，剩下的块数 $\le n$；为了省一半状态，只算 $j \le n$。

### 2. Subproblems（子问题）

- $x(i, j, p)$：当从 $\alpha_i$ 起逆时针剩余 $j$ 块、且当前选择者是 $p$ 时，Liza 能获得的**最大**美味值。$p = 1$ 表示 Liza 选，$p = 2$ 表示 Lie 选。
- 对 $i \in \{0, \ldots, 2n-1\}$、$j \in \{0, \ldots, n\}$、$p \in \{1, 2\}$。

### 3. Relate（递归关系）

- Liza 想**最大化**；Lie 可能想**最小化**（最坏情况下他确实会这么做）。
- 当前选择者可以选任意 proper 的角度，再选一侧。猜一个。
- 关键几何事实：若剩余 $j$ 块（从 $\alpha_i$ 到 $\alpha_{i+j}$），则对任意 $k \in \{1, \ldots, j-1\}$，角度 $\alpha_{i+k}$ 都是 proper 的。
- 选择者吃掉的是：$\alpha_i$ 到 $\alpha_{i+k}$ 之间的 $k$ 块，**或者** $\alpha_{i+k}$ 到 $\alpha_{i+j}$ 之间的 $j-k$ 块。两者互补：吃掉一边，另一边留下作为新的循环区间。
- **Lie 吃的时候，Liza 的美味值不增不减**——因为她没吃到。

于是得到两条递推：

```math
x(i, j, 1) = \max_{k \in \{1,\ldots,j-1\}}
\max
\begin{cases}
v(i, k) + x(i+k,\ j-k,\ 2), \\
v(i+k,\ j-k) + x(i,\ k,\ 2)
\end{cases}
```

```math
x(i, j, 2) = \min_{k \in \{1,\ldots,j-1\}}
\min
\begin{cases}
x(i+k,\ j-k,\ 1), \\
x(i,\ k,\ 1)
\end{cases}
```

**逐项解读**：

- 外层 $\max / \min$ 是选择者的策略：Liza 选**最有利**的 $k$，Lie 选**对 Liza 最不利**的 $k$。
- 内层两个分支对应「吃哪一半」：吃前 $k$ 块，则 Liza 得到 $v(i, k)$，剩下 $(i+k, j-k)$ 由 Lie 选；或者吃后 $j-k$ 块，Liza 得到 $v(i+k, j-k)$，剩下 $(i, k)$ 由 Lie 选。
- $p=2$ 时 Liza 不吃，所以两项都只是「剩下的 subproblem」，没有 $v$ 项。

> 内层用 $\max$ 还是「两者取其一」？这里是**同一个选择者的两层决策**：先选 proper 角度（决定 $k$），再选吃哪一侧。所以外层枚举 $k$，内层对两个分支取 $\max$（Liza 会选更好的那侧）；Lie 那一行同理取 $\min$。

### 4. Topo（拓扑序）

$x(i, j, p)$ 只依赖 $j$ 严格更小的 subproblems（$k \lt j$ 且 $j-k \lt j$），所以按 $j$ 递增计算即可，无环。

### 5. Base（基例）

- $x(i, 1, 1) = t_i$：只剩一块且轮到 Liza，她吃掉，得到该块美味值；
- $x(i, 1, 2) = 0$：只剩一块且轮到 Lie，Liza 什么也得不到；
- 对全部 $i$。

> **† 原文小瑕疵**：PDF 写作「for all $i \in \{1, \ldots, 2n\}$」，而第 2 步的 subproblem 定义域是 $i \in \{0, \ldots, 2n-1\}$。由于下标模 $2n$，$i = 2n$ 与 $i = 0$ 是同一个角度，取哪个集合都不影响结果；但两处下标集不一致，写实现时容易多算一格或越界。按定义域用 $i \in \{0, \ldots, 2n-1\}$ 更稳。

### 6. Original（原问题）

Liza 第一步先选吃哪一半。她自己那半的美味值是 $v(\cdot, n)$，另一半留给 Lie 先选，价值是 $x(\cdot, n, 2)$。于是

```math
\max_{i \in \{0,\ldots,2n-1\}}
\Bigl\{\, x(i, n, 2) + v\bigl((i+n) \bmod 2n,\ n\bigr) \,\Bigr\}
```

即：枚举 Liza 吃掉的那半的起点 $i$（吃 $\alpha_i$ 到 $\alpha_i + \pi$ 的 $n$ 块），剩下从 $(i+n) \bmod 2n$ 起的 $n$ 块由 Lie 先选。

> 注意 $x(i,n,2)$ 与 $v(i+n, n)$ 的配对方向：$x(i,n,2)$ 表示「剩余区间从 $i$ 起、长度 $n$、Lie 先选」，而 Liza 吃掉的是**另一半**，其起点是 $i+n$。两项的起点必须错开 $n$，否则会把同一段算两次。

### 7. Time（时间）

| 项 | 时间 |
|---|---|
| 计算全部 $v(i, j)$ | $O(n^3)$ |
| subproblem 数量 $2(2n)(n+1)$ | $O(n^2)$ |
| 每个 subproblem 的工作量：枚举 $k$ 并取内外层极值 | $O(n)$ |
| 计算 original | $O(n)$ |
| **总计** | $O(n^3)$ |

---

<!-- ===== p7-p9 ===== -->

## [problem] Problem 7-5. [40 points] Shorting Stocks（做空股票）

Bordan Jelfort 是金融交易公司的做空者。他收集了 $s$ 家不同公司 $C = (c_0, \ldots, c_{s-1})$ 连续 $n$ 天的股价信息。公司 $c_i$ 的股价信息是一个按时间排列的序列

```math
P_i = (p_0, \ldots, p_{nk-1})
```

共 $nk$ 个价格，每个价格为正整数；对每个 $j \in \{0, \ldots, n-1\}$，价格 $\{p_{kj}, \ldots, p_{kj+k-1}\}$ 都出现在第 $j$ 天。

一家公司的 **shorting value（做空值）**定义为：**不跳天**的最长严格递减价格子序列的长度。「不跳天」的意思是：若子序列包含第 $i$ 天与第 $j$ 天（$i \lt j$）的两个价格，则它必须至少包含 $\{i, \ldots, j\}$ 中每一天的某个价格。

### (a) [15 points]

描述一个 $O(snk^2)$ 时间的 algorithm，确定哪家公司 $c_i$ 的 shorting value 最高，并返回 $P_i$ 中一个最长的不跳天递减子序列 $S$。

> **[solution]** 对每家公司独立做一次 DP（设 $P = P_i$），最后用 $O(s)$ 取最大。

#### 1. Subproblems（子问题）

- $x(j)$：在 $P[j:]$ 中，**包含价格 $P[j]$** 的、不跳天的最长严格递减子序列长度。
- 对 $j \in \{0, \ldots, nk-1\}$。

> 「包含 $P[j]$」这个限定让递推能「从上一位接过来」；代价是最终答案要取所有 $j$ 的最大值，而不是只看 $x(0)$。

#### 2. Relate（递归关系）

子序列的下一个元素可以在**同一天更晚的位置**，也可以在**下一天**。猜一个。

- 若当前在价格索引 $j$，同一天内还剩

```math
(k - 1) - (j \bmod k)
```

个价格（$j \bmod k$ 是当天内的偏移）。

- 下一天（若存在）另有 $k$ 个价格。
- 所以「下一个候选价格」的最远索引为

```math
f(j) = \min\{\, j + (k - 1) - (j \bmod k) + k,\ \ nk - 1 \,\}
```

- 递推：

```math
x(j) = 1 + \max\Bigl(\{\, x(d) \mid d \in \{j+1, \ldots, f(j)\},\ P[j] \gt P[d] \,\} \cup \{0\}\Bigr)
```

> 为什么最远只到 $f(j)$？因为「不跳天」要求：如果跳到下一天，就必须至少取一天里的一个价格；再往后（第三天）就会漏掉第二天。$f(j)$ 恰好是「下一天最后一个价格」的索引。$\cup \{0\}$ 处理「没有可接的后续」的情形，使 $x(j)$ 至少为 1。

#### 3. Topo（拓扑序）

$x(j)$ 只依赖 $j$ 严格更大的 subproblems，所以按 $j = nk-1, \ldots, 0$ 逆序计算，无环。

#### 4. Base（基例）

- 递推里的 $\cup \{0\}$ 已经覆盖了「后面没有可接元素」的 base；
- 也可以显式写：$x(nk-1) = 1$（只剩一个元素）。

#### 5. Original（原问题）

- 用递归 top-down 或迭代 bottom-up 求全部 subproblems；
- shorting value 为

```math
\max_{j=0}^{nk-1} x(j)
```

- 存 parent pointers 以恢复子序列 $S$。

#### 6. Time（时间）

- subproblem 数量：$nk$；
- 每个 subproblem 的工作量：$O(k)$（扫描至多 $(k-1)-(j \bmod k)+k \lt 2k$ 个候选）；
- original 工作量：$O(nk)$；
- 总时间

```math
O(nk^2)
```

对 $s$ 家公司各做一次，总时间 $O(snk^2)$，符合要求（原文把「对每家公司做一次」计入了 $O(snk^2)$ 的表述）。

### (b) [25 points]

用模板代码写 Python 函数 `short_company(C, P, n, k)`，实现 (a) 中的 algorithm。

> **[solution]** 官方给出两版：迭代 bottom-up 与递归 top-down。

> **† 排版说明**：这两段代码在 PDF 的文本层里**缩进信息已丢失**（pdftotext 提取出的每一行都齐头，且部分行号与代码粘连）。Python 的语义完全由缩进决定，逐字照抄会得到 `IndentationError` 或错误的控制流。下面的缩进是**按语义重建**的，原文的变量名、注释与语句顺序未改。
>
> **哪些缩进是确定的、哪些是推断的**——必须分清，不要把这当成逐字复原：
>
> - **确定**：`def` 内的语句体、`for i in range(len(C)):` 的循环体、`if memo[j] is None:` 的语句体——这些由 Python 语法强制，只有一种可能。
> - **确定**：`if x[best] > len(S):`（版本一）与 `if opt > len(S):`（版本二）在 `for i` 内、`for j` 循环**之后**——由「每家公司比较一次」的语义决定。
> - **推断**：版本一的 `if x[best] < x[j]: best = j` 必须放在 `for d` 循环**之后**、`for j` 循环**之内**。PDF 的缩进残迹把这两行显示得比 `if (p[j] > p[d])` 更深，若照此还原会把它塞进 `for d` 内部，于是 `best` 只在「严格改进」时更新，会漏掉最大值。按算法正确性只能放在 `for d` 外；原文 PDF 无法证实这一点，此处按语义定。
> - **推断**：版本一 `if x[best] > len(S):` 分支下的三行（`c, S = ...`、`while`、`S = tuple(S)`）的相对层级；`S = tuple(S)` 在 `for i` 外、`return` 之前。



**版本一：iterative bottom-up（迭代自底向上）**

```python
# 迭代 bottom-up
def short_company(C, P, n, k):
    S = []
    for i in range(len(C)):
        p = P[i]
        x = [1 for _ in range(n*k)]     # subproblem 记忆表
        r = [None for _ in range(n*k)]  # parent pointer 记忆表
        best = 0
        for j in range(n*k - 1, -1, -1):  # 计算记忆表
            f = min(j + (k - 1) - (j % k) + k, n*k - 1)
            for d in range(j + 1, f + 1):
                if (p[j] > p[d]) and (1 + x[d] > x[j]):
                    x[j] = 1 + x[d]
                    r[j] = d
            if x[best] < x[j]:
                best = j
        if x[best] > len(S):            # 沿 parent pointers 回溯
            c, S = C[i], []
            while best != None:
                S.append(p[best])
                best = r[best]
    S = tuple(S)
    return (c, S)
```

**版本二：recursive top-down（递归自顶向下）**

```python
# 递归 top-down
def short_company(C, P, n, k):
    S = []
    for i in range(len(C)):
        p = P[i]
        memo = [None for _ in range(n*k)]  # subproblem 与 parent 的记忆
        def dp(j):                                     # 递归函数
            if memo[j] is None:
                f = min(j + (k - 1) - (j % k) + k, n*k - 1)
                x, r = 1, None
                for d in range(j + 1, f + 1):
                    x_, _ = dp(d)
                    if (p[j] > p[d]) and (1 + x_ > x):
                        x, r = 1 + x_, d
                memo[j] = (x, r)
            return memo[j]
        best, opt = 0, 0
        for j in range(n*k):                           # 计算 subproblems
            x, _ = dp(j)
            if x > opt:
                best, opt = j, x
        if opt > len(S):                               # 沿 parent pointers 回溯
            c, S = C[i], []
            while best != None:
                S.append(p[best])
                _, best = dp(best)
    S = tuple(S)
    return (c, S)
```

### 代码要点

**要点 1：`best` 的更新位置**。版本一从 $j = nk-1$ 往前扫，`if x[best] < x[j]: best = j` 用**严格小于**；版本二从 $j = 0$ 往后扫，`if x > opt` 也用严格大于。两版在**并列**时保留的都是「先遇到」的那个索引（版本一保留较大索引，版本二保留较小索引），但序列长度相同。题目只要求返回「一个」最长子序列，不指定 tie-break，所以两版都对。

**要点 2：回溯条件 `if x[best] > len(S)`**。这行在 `for i` 内、`for j` 外：每算完一家公司就比较一次，只有更长的序列才替换 `S`。因为 `x` 的初值全为 1、`shorting value` 至少为 1，第一家公司必然满足 `1 > 0` 而入选。

**要点 3：`c` 的作用域**。`c` 只在 `if x[best] > len(S):` 分支内赋值。由于该分支在第一次迭代必然进入（$x[\text{best}] \ge 1 \gt 0 = \text{len}(S)$），`return (c, S)` 时 `c` 一定已绑定；若把 `x` 初值改成 0，这里会抛 `UnboundLocalError`。

**要点 4：`while best != None` 的回溯方向**。`S.append(p[best])` 先追加**当前**价格，再把 `best` 跳到 `r[best]`——而 `r[best]` 是**更大**的索引（DP 定义 $x(j)$ 从 $P[j]$ 往后找）。所以 `S` 按**时间正序**排列，且价格严格递减；这正是题目要的 chronological subsequence，不需要再反转。注意 `p[best]` 是序列中**最早也最大**的那个价格，不是最小。

**要点 5：复杂度**。`x` 与 `r` 各长 $nk$，外层对每家公司的内层是 $O(nk)$ 个 subproblem、每个扫 $O(k)$，所以单家公司 $O(nk^2)$，全部 $s$ 家 $O(snk^2)$。递归版有 $O(nk)$ 的 recursion depth 风险（Python 默认递归上限约 1000），大测试用例上可能栈溢出——这是 top-down 版相对 bottom-up 版的真实劣势。

---

<!-- ===== p10 ===== -->

## [section] 版权页

MIT OpenCourseWare，<https://ocw.mit.edu>。6.006 *Introduction to Algorithms*，Spring 2020。

---

## [note] 这份解答的训练目标：把「约束」翻译成「状态」

**其一：DP 的难点从来不是递推式，而是「状态里该放什么」。** 7-1 把「冷却期还剩几天」压进 suffix 参数 $i$（因为冷却信息只向前传两天，展开成显式项即可）；7-2 把「年龄—距离的顺序」压成两条有序序列的下标 $(i,j)$；7-3 把「奇偶」压成状态位 $i \in \{0,1\}$；7-4 把「当前选择者是谁」压成 $p \in \{1,2\}$；7-5 把「下一天」压成索引上界 $f(j)$。五个状态的来源各不相同，但判据是同一条：**凡是递推时需要回忆的历史，都必须出现在参数里；凡是由参数能算出来的，就不要放进状态**。

**其二：base case 是 DP 里最容易写错、也最容易被评分盯上的地方。** 7-2 的 $x(i, n^2) = \infty$ 如果写成 0，整个 DP 会允许「虎没笼子」；7-4 的 $x(i,1,2)=0$ 与 $x(i,1,1)=t_i$ 直接编码「最后一块谁吃」；7-5 的 $\cup\{0\}$ 保证 $x(j) \ge 1$。评分细则把 base 单列 1 分，不是形式主义——它检验你是否真的走通了边界。

**其三：$O(n^3)$ 与 $O(snk^2)$ 这两个界必须能对上「状态数 × 每状态工作量」。** 7-2 是 $(n+1)(n^2+1)$ 个状态、每个 $O(1)$；7-4 是 $O(n^2)$ 个状态、每个 $O(n)$；7-5 是 $nk$ 个状态、每个 $O(k)$。反过来，如果先写递推再「猜」一个界，几乎一定对不上。**先数状态、再数每个状态枚举多少种 guess**，这条顺序在 6.006 的所有 DP 题里都成立。
