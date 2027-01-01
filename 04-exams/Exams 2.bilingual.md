# 6.006 Solution: Final（期末考·解答）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册（quiz booklet）。请先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 180 分钟，满分 180 分。不要在任何一道题上停留太久。先浏览全部题目（skim），再按最能推进的顺序动手。
- 允许携带三张双面 letter-sized（信纸尺寸）的手写笔记。不允许 calculators（计算器）、cell phones（手机）及其他 programmable 或 communication devices。
- 把解答写在预留空白处。答题页会被扫描、按题拆分后分别评分。空白不够时写「Continued on S1」（或 S2–S7），并在考试末尾对应的 scratch page（草稿页）上续写。
- 不要把时间与纸张浪费在重新推导 lecture、recitation 或 problem sets 里学过的事实上，直接引用即可。
- 写 algorithm 时，清楚的英文描述就够，不要求 pseudo-code（伪代码）。但必须论证 correctness（正确性），并分析 asymptotic running time。即使没达到要求的 bound，correct 的低效解也有 partial credit。
- 仔细看每题的 instructions。视题目而定，不完整的答案也可能得 partial credit。

## 分值表（Points）

| Problem | Parts | Points |
|---|---|---|
| 1: Information | 2 | 2 |
| 2: Decision Problems | 10 | 40 |
| 3: Sorting Sorts | 2 | 24 |
| 4: Pythagorean Quad | 1 | 14 |
| 5: Animal Counting | 1 | 20 |
| 6: Limited Connections | 1 | 14 |
| 7: On the Street | 1 | 14 |
| 8: RGB Graph | 1 | 18 |
| 9: Separated Subsets | 1 | 16 |
| 10: A Feast for Crowns | 1 | 18 |
| Total | | 180 |

`Name:` ＿＿＿＿＿＿＿＿＿＿＿＿　　`School Email:` ＿＿＿＿＿＿＿＿＿＿＿＿

> 原表为合并单元格排版，文字层把 Parts 与 Points 压成一列；上表按每行两个数字的语义还原（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

> **Solution：** OK！（送分）

**（b）[1 point]** 在每一页顶端写下你的名字。

> **Solution：** OK！（送分）

---

## Problem 2. [40 points] Decision Problems（判定题，10 parts）

对下面每个问题，圈出 T（True）或 F（False），并在方框里简述理由（一句话或一张图就够）。每题 4 分：2 分给答案，2 分给 justification。若答案与理由都留空，得 1 分。

**（a）** T　F　$2^{2n} \in \Theta(2^n)$。

> **Solution：False。** 这个命题等价于说：取 $k = 2^n$ 时 $k^2 \in O(k)$。指数上的常数在 asymptotically（渐近意义下）是有影响的！

**（b）** T　F　若 $T(n) = \frac{9}{4}\,T\!\left(\tfrac{2}{3}n\right) + n^2$ 且 $T(1) = \Theta(1)$，则 $T(n) = O(n^2)$。

> **Solution：False。** 这是 Master Theorem 的 Case II：这里 $a = \frac{9}{4}$，$b = \frac{2}{3}$，$f(n) = n^2$，而
>
> ```math
> n^2 = \Theta\!\left(n^{\log_{3/2}(9/4)} \lg^{0} n\right)
> ```
>
> 因此该 recurrence 求值为 $T(n) = \Theta(n^2 \lg n)$，并不是 $O(n^2)$。

> 注一：原 PDF 的 text layer 把分数压平成「49」「23」这类数字串，视觉核对后还原为 $a = 9/4$、$b = 2/3$（†）。
>
> 注二（译者注）：官方解答自身有一处不自洽——若 $b = 2/3 < 1$，则 $\log_b a = \log_{2/3}(9/4) = -2$，与该行写出的指数 $\log_{3/2}(9/4) = 2$ 互为相反数；严格说 Master Theorem 要求 $b > 1$。按解答给出的指数 2 走 Case II 得到的 $\Theta(n^2\lg n)$ 才是官方结论，这里照原文保留这个矛盾而不擅自「修好」。

**（c）** T　F　在一个初始为空的 data structure 上，把一个 amortized $O(1)$ 的 operation 执行 $n$ 次，worst-case 耗时 $O(n)$。

> **Solution：True。** 这正是 amortization（摊还分析）的定义。

**（d）** T　F　给定含 $n$ 个 comparable items 的 array $A$，用 merge sort 对 $A$ 排序。排序过程中，$A$ 里每个 item 都只与 $O(\log n)$ 个其他 item 做过 comparison。

> **Solution：False。** 反例：在最后一步 merge 中，两个已排序的半区各含 $\Theta(n)$ 个元素，其中一个 array 的单个 item 可能和另一个 list 的**所有** items 都比较过。

**（e）** T　F　给定存有 $n$ 个 comparable keys 的 binary min-heap，可以在 $O(n)$ 次 comparisons 内建出装同样 items 的 Set AVL Tree。

> **Solution：False。** 若这样的 algorithm $A$ 存在，我们就能在 $O(n)$ 时间内对 array of comparable items 排序，这与 $\Omega(n \lg n)$ 的 comparison sort lower bound（比较排序下界）矛盾。具体做法是：先用 $O(n)$ 次 comparisons 从 array 建 binary min-heap，再用 $A$ 用 $O(n)$ 次 comparisons 构造 Set AVL Tree，最后返回它的 traversal order（in-order 遍历顺序即 sorted order）。

**（f）** T　F　给定 directed graph $G = (V, E)$，从 $s \in V$ 跑 breadth-first search。处理顶点 $u$ 时，若某个 $v \in \mathrm{Adj}^{+}(u)$ 已被处理过，则 $G$ 含 directed cycle。

> **Solution：False。** BFS 不能用来找 directed cycles。反例：$V = \{s, a, b, t\}$，$E = \{(s,t), (s,a), (a,b), (b,t)\}$。从 $s$ 跑 BFS 会依次处理层 $\{s\}$、$\{a, t\}$、$\{b\}$。处理顶点 $b$ 时，$t \in \mathrm{Adj}^{+}(b)$ 已被处理过，但 $G$ 是一个 DAG。

**（g）** T　F　在 weighted graph $G = (V, E, w)$ 上从 $v$ 出发跑 Bellman-Ford，若存在 witness〔见证点〕$v \in V$ 使 $\delta_{|V|}(s, v) < \delta_{|V|-1}(s, v)$，则 $v$ 位于 $G$ 的一个 negative-weight cycle 上。

> **Solution：False。** witness 只保证它**可从**某个 negative-weight cycle 到达，它本身未必在 negative-weight cycle 上。

**（h）** T　F　对 weighted complete graph 使用 Floyd-Warshall 与 Johnson's Algorithm 求 all-pairs shortest paths，两者的 asymptotic running time 相同。

> **Solution：True。** complete graph 是 dense 的，即 $|E| = \Theta(|V|^2)$，所以 Johnson's algorithm 的
>
> ```math
> O(|V|^2 \lg |V| + |V|\,|E|) = O(|V|^3)
> ```
>
> 与 Floyd-Warshall 相同。

**（i）** T　F　若存在多项式时间算法求解 0-1 Knapsack，则也存在多项式时间算法求解 Subset Sum。

> **Solution：True。** Subset Sum 是 0-1 Knapsack 的特例。具体地，可以在线性时间内把 Subset Sum 的 instance（实例）$(A, T)$ 转成等价的 0-1 Knapsack instance：对每个 $a_i \in A$ 建一个 item $i$，其 size $s_i = a_i$、value $v_i = a_i$，背包容量为 $T$；然后用 0-1 Knapsack 的多项式时间算法求解。

**（j）** T　F　假设 decision problem $A$ 有 pseudopolynomial-time algorithm。若 $\mathrm{P} \ne \mathrm{NP}$，则 $A$ 不可在多项式时间内求解。

> **Solution：False。** 一个问题完全可以同时拥有 pseudopolynomial-time algorithm 与 polynomial-time algorithm。事实上，任何 polynomial-time algorithm 本身也是 pseudopolynomial-time algorithm！

---

## Problem 3. [24 points] Sorting Sorts（各种排序）

**（a）[12 points]** 若 integer array $A$ 中恰有 $k$ 个偶数，且 $A$ 中的奇数按 sorted order 出现，则称 $A$ 是 k-even-mixed。给定含 $n$ 个 distinct integers 的 k-even-mixed array $A$，其中 $k = \lceil n/\lg n\rceil$，描述一个 $O(n)$ 时间算法对 $A$ 排序。

> **Solution：** 扫描 $A$，把偶数按原顺序放进 array $A_E$，把奇数按原顺序放进 $A_O$（于是 $|A_E| = k$，$|A_O| = n - k$）。$A_O$ 按定义就是排好的；$A_E$ 可以用 merge sort 等在
>
> ```math
> O(k \lg k) = O\!\left(\frac{n}{\lg n}\lg\frac{n}{\lg n}\right) = O(n)
> ```
>
> 时间内排好。然后用 merge sort 的 merge step 把已排序的 $A_E$ 与 $A_O$ 合并回 $A$，这一步 $O(n)$。总时间为 $O(n)$。

**常见错误（Common Mistakes）：**

- 用 insertion sort；
- 拆成非常数个子数组再试图 merge；
- 用 binary search 把偶数插进奇数序列（但插入要线性 shift）；
- 用 radix sort 或 counting sort。

**（b）[12 points]** 设 $A$ 是 $n$ 个正整数 pair $(x_i, y_i)$ 的 array，且对所有 $i \in \{0,\ldots,n-1\}$ 有 $x_i, y_i < n^2$。pair $(x,y)$ 的 power 为整数 $x + ny$。描述一个 $O(n)$ 时间算法把 $A$ 中的 pairs 按 power 递增排序。

> **Solution：** 首先注意：对任意整数 $y > 1$ 与任意 $x \in \{0,\ldots,n^2-1\}$，都有 $x < ny$。扫描 $A$，把 $y = 1$ 的 pairs 放进 array $A_1$，其余的放进 $A_2$。对 $A_1$，直接算出并比较各自的 power $x + n$ 来排序；这些值上界为 $O(n^2)$，所以可以用 Radix sort 在 $O(n)$ 时间排好。对 $A_2$，用 tuple sort（元组排序）：先按 $x$ 排，再按 $y$ 排（因为 power 对 $y$ 的变化更敏感）。由于 $x$ 与 $y$ 的上界都是 $O(n^2)$，可以用 Radix sort 作为 tuple sort 的 stable sorting algorithm，从而在 $O(n)$ 时间排好 $A_2$。最后用 merge sort 的 merge step 在 $O(n)$ 时间内把 $A_1$ 与 $A_2$ 合并回 $A$，总计 $O(n)$。

**常见错误：**

- 没有单独处理 $y = 1$（此时 $x$ 可能大于也可能小于 $n \cdot 1$）；
- 显式地算出 power（它可能有 exponential size）；
- 把两个有交叠的 list 直接 concatenate，而不是 merge。

---

## Problem 4. [14 points] Pythagorean Quad（毕氏四元组）

[Figure 1：原文此处为一幅直角三角形示意图，直角边标 $a$、$b$、$c$，斜边标 $d$，用于直观呈现 $d^2 = a^2 + b^2 + c^2$。原图为矢量插图，文字层无内容，此处以文字描述保留其结构]

Pythagorean Quad 由四个整数 $(a,b,c,d)$ 组成，满足

```math
d = a^2 + b^2 + c^2
```

给定含 $n$ 个 distinct positive integers 的 array $A$，描述一个 $O(n^2)$ 时间算法，判定 $A$ 中是否存在四个整数构成 Pythagorean Quad，其中 $A$ 里的整数允许在该 Quad 中重复出现。请说明 running time 属于 worst-case、expected 还是 amortized。

> **Solution：** 首先观察到：只需找 $(a,b,c,d)$ 使 $a^2 + b^2 = d^2 - c^2$。令 $P$ 为 $A$ 中整数构成的全部 $n^2$ 个 ordered pairs（pair 内允许重复取同一整数）。建一个空 hash table $H$；对每个 $(a,b) \in P$ 计算 $a^2 + b^2$ 并插入 $H$。然后对每个 $(c,d) \in P$ 计算 $d^2 - c^2$ 并在 $H$ 中 lookup。若该值在 $H$ 中，则某个 $a^2 + b^2$ 等于某个 $d^2 - c^2$，返回「Pythagorean Quad 存在」；若所有 $d^2 - c^2$ 都不在 $H$ 中，返回「不存在」。每个 $a^2+b^2$ 或 $d^2-c^2$ 都能常数时间算出，所以全部计算 worst-case 为 $O(n^2)$；而 hash table 的插入与 lookup 是 expected $O(n^2)$。故该 algorithm 总时间 expected 为 $O(n^2)$。

**常见错误：**

- 算出涉及 logarithms 或 square roots 的非整数；
- 把 worst-case running time 说成 amortized；
- 写出错误的 dynamic program；
- 写出错误的 four-finger algorithm。

---

## Problem 5. [20 points] Animal Counting（动物计数）

PurpleRock Park 是一片 wildlife reserve，划分为若干 zone。每个 zone 有一位 park ranger，随时间记录不同 species 动物的 current sightings。旧的 sighting 会被定期从数据库中移除。若公园任一单个 zone 的 current records 中，species $s$ 的 sighting 数至少为 100，则称 species $s$ 是 common。

请描述一个 database 存储 animal sightings，支持以下四个 operations，其中 $n$ 是 operation 发生时 database 中已存的 sighting 数。并说明 running time 属于 worst-case、expected 还是 amortized。

| Operation | 语义 | 时间要求 |
|---|---|---|
| `initialize()` | 初始化空 database | $O(1)$ |
| `add sighting(s, i)` | 记录 species $s$ 在 zone $i$ 的最新一条 sighting | $O(\log n)$ |
| `remove oldest()` | 移除 database 中最旧的一条 sighting | $O(\log n)$ |
| `is common(s)` | 基于尚未移除的 sightings 返回 species $s$ 是否 common | $O(1)$ |

> **Solution：** 为实现这个 database，维护以下 data structures：
>
> - 一个 hash table $H$，把每个 species $s$ 映射到一棵 Set AVL Tree $T_s$；
> - 每棵 $T_s$ 存 pairs $(i, c_i)$，其中 $i$ 是 zone 编号，$c_i$ 是 species $s$ 在 zone $i$ 的 sighting 数，以 zone 编号为 key；
> - 对每棵 $T_s$ 中每个节点 $x$ 做 augmentation（增强）：$x.m$ 表示 $x$ 的 subtree 中任何 zone 的 sighting 数的最大值。$x.m$ 可由两个孩子的 augmentation 在 $O(1)$ 时间维护，即 $x.m = \max\{x.\mathrm{left}.m,\ x.\mathrm{key},\ x.\mathrm{right}.m\}$；
> - 一个 doubly-linked list（双向链表）$L$，按加入 database 的先后顺序存当前全部 sightings $(s,i)$，最旧的位于表头（front）。
>
> **`initialize()`：** 建空的 $H$ 与空的 $L$，worst-case $O(1)$。
>
> **`add_sighting(s, i)`：** 在 $H$ 中 lookup $s$ 得到 $T_s$，expected $O(1)$（若 $s$ 不在 $H$ 中，插入 $s$ 并映射到一棵空 $T_s$，expected amortized $O(1)$）。然后在 $T_s$ 中找 zone $i$：若 $i$ 不在 $T_s$，插入 $(i, 1)$；否则 $i$ 已在，删掉 $(i, c_i)$ 再插入 $(i, c_i + 1)$。在维护 augmentation 的同时插入/删除 $T_s$ 中的 item 需要 worst-case $O(\log n)$（species $s$ 至多可能有 $n$ 条 sightings）。最后把 $(s,i)$ 插到 $L$ 的尾部，worst-case $O(1)$。故该 operation 为 $O(\log n)$ expected amortized，且直接维持 database 的 invariants（不变式）。
>
> **`remove_oldest()`：** 从 $L$ 表头删掉最旧的 pair $(s,i)$，worst-case $O(1)$。在 $H$ 中 lookup $s$ 得 $T_s$（expected $O(1)$）；再在 $T_s$ 中 lookup $i$ 并把 $c_i$ 减一。若 $c_i$ 减到零，则从 $T_s$ 中删掉 $i$。若 $T_s$ 变空，则从 $H$ 中删掉 $s$，expected amortized $O(1)$。该 operation 为 $O(\log n)$ expected amortized，并直接维持 invariants。
>
> **`is_common(s)`：** 在 $H$ 中 lookup $s$，返回「$s$ 是否在 $H$ 中，且 $T_s$ 根节点存的 max 是否大于等于 100」，expected $O(1)$。基于该数据结构的 invariants，此操作是正确的。

---

## Problem 6. [14 points] Limited Connections（受限连通）

对任意 weighted graph $G = (V,E,w)$ 与整数 $k$，定义 $G_k$ 为删掉 $G$ 中所有 weight 大于或等于 $k$ 的边后得到的图。

给定 connected undirected weighted graph $G = (V,E,w)$，其中每条边的 weight 都是 unique integer，描述一个 $O(|E| \log |E|)$ 时间算法求出使 $G_k$ **不连通** 的最大 $k$。

> **Solution：** 构造含 $G$ 中 $|E|$ 个 distinct edge weights 的 array $A$，用 merge sort 等在 $O(|E| \lg |E|)$ 时间内排序。接下来用 binary search 找 $k$：取 $A$ 中一个 edge weight $k'$（初始取中位数），跑一个 reachability（可达性）算法（例如 Full-BFS 或 Full-DFS），在 $O(|E|)$ 时间内算出任意顶点 $x \in V$ 的可达集。若从 $x$ 恰好可达 $|V|$ 个顶点，则 $G_{k'}$ 连通，故 $k > k'$，在严格更大的 $k'$ 值中递归；否则 $G_{k'}$ 不连通，故 $k \le k'$，在非严格更小的 $k'$ 值中递归。每步把搜索范围按常数比例缩小（始终取未搜索空间的中位 index weight），binary search 在 $O(\log |E|)$ 步后终止，给出满足 $G_k$ 不连通的最大 $k$。该 algorithm 排序用 $O(|E| \lg |E|)$，求一次可达性 $O(|E|)$，共做 $O(\lg |E|)$ 次，故总时间 $O(|E| \lg |E|)$。

**常见错误：**

- 对所有 edge weights 做线性过滤，而不是用 binary search；
- 用 Dijkstra / Bellman-Ford 低效地求 reachability；
- 只写一句「Use Dijkstra」。

---

## Problem 7. [14 points] On the Street（在路上）

好友 Dal 与 Sean 想开车横跨全国，从 Yew Nork 到 Fan Sancrisco：白天在城市之间开车，每晚在某城市住 hotel。全国共有 $n$ 个城市。对每个城市 $c_i$，他们整理了：

- 在城市 $c_i$ 的 hotel 住一晚所需的正整数 expense $h(c_i)$；
- 一个 list $L_i$，列出从 $c_i$ 一天之内可开到的至多 10 个其他城市，并对每个 $c_j \in L_i$ 给出从 $c_i$ 直接开到 $c_j$ 的正整数 expense $g(c_i, c_j)$。

描述一个 $O(nd)$ 时间算法，判定他们能否在至多 $d$ 天内从 Yew Nork 开到 Fan Sancrisco，且沿途总 expense 不超过 $b$。

> **Solution：** 令 $C = \{c_0,\ldots,c_{n-1}\}$，$c_s$ 表示 Yew Nork，$c_t$ 表示 Fan Sancrisco。构造图 $G$：
>
> - 对每个 city $c_i \in C$ 与每个 day $d' \in \{0,\ldots,d\}$ 建顶点 $(c_i, d')$，表示「第 $d'$ 天开始前的那一晚住在 city $c_i$」；
> - 对每个 $c_i \in C$、$c_j \in L_i$、$d' \in \{0,\ldots,d-1\}$ 建有向带权边 $((c_i,d'), (c_j,d'+1))$，weight 为 $g(c_i,c_j) + h(c_j)$。
>
> 于是 $G$ 中从 $(c_s, 0)$ 到任一顶点 $(c_t, d')$（$d' \in \{0,\ldots,d\}$）的 path（路径）的 weight，就对应从 Yew Nork 到 Fan Sancrisco 在至多 $d$ 天内的一条驾车路线的 expenses（这里假设到达 $c_t$ 后也住一晚；其他假设同样可行）。$G$ 是 acyclic（无环）的，因为每条边总是从较小 day 的顶点连到较大 day 的顶点，所以跑 DAG Relaxation 求从 $(c_s,0)$ 出发的 single-source shortest paths（单源最短路）。然后返回：是否存在某个 $d' \in \{0,\ldots,d\}$ 使 $\delta((c_s,0),(c_t,d')) \le b$。$G$ 有 $O(nd)$ 个顶点与 $O(nd)$ 条边（因为所有 $i$ 都有 $|L_i| \le 10$），所以 DAG relaxation 用 $O(nd)$ 时间，检查全部目的值用 $O(d)$ 时间，总时间 $O(nd)$。

**常见错误：**

- 没有考虑「少于 $d$ 天」的路径（或考虑了多于 $d$ 天的路径）；
- 没有强制每晚必须住 hotel；
- 没有把 hotel 费用算进去。

---

## Problem 8. [18 points] RGB Graph（RGB 图）

设 $G = (V,E,w)$ 是 weighted directed graph。设 $c : V \to \{r,g,b\}$ 把每个顶点 $v$ 指派到颜色 $c(v)$，分别代表 red、green、blue。对 $x \in \{r,g,b\}$，

- $V_x$ 是颜色为 $x$ 的顶点集，即 $V_x = \{v \in V \mid c(v) = x\}$；
- $E_x$ 是从 $V_x$ 中顶点发出的边集，即 $E_x = \{(u,v) \in E \mid u \in V_x\}$。

假设 $G$ 与着色 $c$ 满足：

1. $E$ 中每条边要么连接两个同色顶点，要么从 red 指向 green，要么从 green 指向 blue。
2. $|V_r| = |E_r| = O(|V|)$，且 $E_r$ 中的边有相同的正整数 weight $w_r$。
3. $|V_g| = |E_g| = O(|V|^{0.99})$，且 $E_g$ 中的边有非负整数 weights。
4. $|V_b| = |E_b| = O(\sqrt{|V|})$，且 $E_b$ 中的边可有正整数或负整数 weights。

给定 $G$、$c$、red 顶点 $s \in V_r$ 与 blue 顶点 $t \in V_b$，描述一个 $O(|V|)$ 时间算法计算 $\delta(s,t)$，即从 $s$ 到 $t$ 的任意 path 的最小 weight。

> **Solution：** 从 $s$ 到 $t$ 的任何 path 都是「先走 $E_r$ 中的边，再走 $E_g$ 中的边，最后走一段（可能为空）$E_b$ 中的边」。所以我们逐步计算 $G$ 中的最小 weight 距离：先用 $E_r$，再用 $E_g$，最后用 $E_b$。
>
> **Step 1：** 构造 unweighted graph $G' = (V', E')$，其中 $E' = E_r$，顶点集为这些边出现的全部顶点，即 $V' = \bigcup_{(u,v) \in E_r} \{u,v\}$（它含 $V_r$ 与 $V_g$ 中的顶点）。在 $G'$ 中从 $s$ 跑 breadth-first search 求 unweighted distances。则 $G$ 中从 $s$ 到 $V' \cap V_g$ 中任一 green 顶点的最小 weight 距离，等于 $w_r$ 乘上该 unweighted distance。$G'$ 规模为 $O(|V|)$，故本步 $O(|V|)$。
>
> **Step 2：** 构造 weighted graph $G'' = (V'', E'')$：顶点 $s$ 连一条新的有向边到 $V' \cap V_g$ 中的每个 green 顶点，weight 为它在 Step 1 中求得的距离（即从 $s$ 到该顶点的最小 weight），再加上 $E_g$ 的边与这些边出现的顶点。$G''$ 中所有权重为正，故从 $s$ 在 $G''$ 中跑 Dijkstra。于是到 $V'' \cap V_b$ 中任一 blue 顶点 $v$ 的距离，就是从 $s$ 到 $v$ 在 $G$ 中只走 red 或 green 边的最小 weight。$G''$ 规模为 $O(1 + |V_g| + |E_g|) = O(|V|^{0.99})$，本步耗时 $O(|V|^{0.99}\lg|V|^{0.99}) = O(|V|)$。
>
> **Step 3：** 构造 weighted graph $G''' = (V''', E''')$：顶点 $s$ 连一条新的有向边到 $V'' \cap V_b$ 中的每个 blue 顶点，weight 为它在 Step 2 中求得的距离，再加上 $E_b$ 的边与这些边出现的顶点。$G'''$ 中权重可正可负，故从 $s$ 在 $G'''$ 中跑 Bellman-Ford。算出的到 $t$ 的距离就是 $G$ 中从 $s$ 到 $t$ 的最小 weight path，正是所求。$G'''$ 规模为 $O(1 + |V_b| + |E_b|) = O(\sqrt{|V|})$，本步耗时 $O(\sqrt{|V|} \cdot \sqrt{|V|}) = O(|V|)$，总计 $O(|V|)$。

**常见错误：**

- 只正确地求了每种颜色内部的最短路，却没有把它们正确地接起来；
- 假设从 $s$ 到 $t$ 的最优路径一定经过离 $s$ 最近的 green 顶点；
- 在 red 图或 green 图上求 APSP（低效）；
- 对可能有环的图套用 DAG relaxation；
- 假设 $|V| = |E|$ 就说明图至多有一个环（这只在连通时才成立）。

---

## Problem 9. [16 points] Separated Subsets（分离子集）

对任意整数集合 $S$ 与任意正整数 $m, k$，称 $S$ 的子集 $S' \subseteq S$ 是 $(m,k)$-separated subset，若 $S'$ 之和为 $m$，且每对 distinct integers $a, b \in S'$ 满足 $|a - b| \ge k$。给定正整数 $m, k$ 与含 $n$ 个 distinct positive integers 的集合 $S$，描述一个 $O(n^2 m)$ 时间算法统计 $S$ 的 $(m,k)$-separated subsets 个数。

> （解本题时可假设单个 machine word 足够大，能容纳算法过程中算出的任意整数。）

> **Solution：**
>
> **1. Subproblems（子问题）**
>
> - 先把 $S$ 中整数递增排序到 array $A$，用 merge sort 等，$O(n \lg n)$；记 $A = (a_0,\ldots,a_{n-1})$。
> - 定义 $x(i,j)$：suffix（后缀）$A[i:]$ 中 $(j,k)$-separated subsets 的个数。
> - 其中 $i \in \{0,\ldots,n\}$，$j \in \{0,\ldots,m\}$。
>
> **2. Relate（建立递推）**
>
> - 把「使用 $A[i]$ 的 $(j,k)$-separated subsets」与「不使用 $A[i]$ 的」相加。
> - 若使用 $A[i]$（即 $A[i] \le j$）：
>   - 那么 $A[i:]$ 中任何小于 $A[i] + k$ 的整数都不能再用；
>   - 令 $f(i)$ 为大于 $i$ 的最小 index 使 $A[f(i)] - A[i] \ge k$；
>   - 于是递归地数 $x(f(i),\ j - A[i])$。
> - 若不使用 $A[i]$，则递归数 $x(i+1, j)$。
>
> ```math
> x(i,j) = \begin{cases} x(f(i),\ j - A[i]) + x(i+1,\ j) & \text{if } A[i] \le j \\ x(i+1,\ j) & \text{otherwise} \end{cases}
> ```
>
> **3. Topo（拓扑序）**
>
> - 子问题 $x(i,j)$ 只依赖严格更大的 $i$，故 acyclic（无环），可以按 $i$ 递减的顺序计算。
>
> **4. Base（基本情况）**
>
> - $x(n, 0) = 1$：空子集总是可达成的；
> - $x(n, j) = 0$（$j > 0$）：空集之和不可能为正数。
>
> **5. Original（原问题）**
>
> - 答案是 $x(0, m)$，即 $A$ 中 $(m,k)$-separated subsets 的个数。
>
> **6. Time（时间）**
>
> - 子问题个数：$(n+1)(m+1) = O(nm)$；
> - 每个子问题的工作量：用线性扫描找 $f(i)$，$O(n)$；
> - 总时间 $O(n^2 m)$；
> - 注：$f(i)$ 也可用 binary search 在 $O(\lg n)$ 求出，或由 $f(i-1)$ 以 amortized $O(1)$ 推出，但这些优化并非拿满分所必需。

---

## Problem 10. [18 points] A Feast for Crowns（王冠之宴）

Ted Snark 正为 Southeros 的女王及 guests 筹办 feast，任务是把他们安排在长条 banquet table 的一侧就座。

- Ted 有 $2n$ 位 guest 的 list，每位 guest $i$ 有已知的 distinct positive integer $f_i$，表示该 guest 在女王心中的 favor。
- Ted 必须恭敬地安排座位：女王坐正中央，两侧各 $n$ 位 guest，guests 的 favor 随远离女王 monotonic decreasing；任何坐在 guest $i$ 与女王之间的 guest，其 favor 都必须大于 $f_i$。
- 此外每位 guest 都憎恨其他每位 guest：对每对 guests $i,j$，Ted 知道正整数 mutual hatred $d(i,j) = d(j,i)$。

给定这些信息，描述一个 $O(n^3)$ 时间算法求出一个 respectful seating order，使相邻就座 guest 的 mutual hatred 之和最小。正确的 $O(n^4)$ 时间算法可得可观的 partial credit。

> **Solution：**
>
> **1. Subproblems**
>
> - 把 guests 按 favor 递增排序成 $F = (f_0,\ldots,f_{2n-1})$，用 $O(n \lg n)$。
> - 把 $F$ 分成两个长度各为 $n$ 的 subsequence（子序列），与一个 respectful seating 一一对应。
> - 定义 $x(i, j_L, j_R, n_L)$：把 suffix $F[i:]$ 中的 $n - i$ 位 guest 恭敬地安置在女王两侧、使总 hatred 最小时的值；其中左侧坐 $n_L$ 位，右侧坐 $n_R = (n-i) - n_L$ 位，且 guest $j_L < i$ 已坐在左侧第 $n_L + 1$ 个位置，guest $j_R < i$ 已坐在右侧第 $n_R + 1$ 个位置。
> - 其中 $i \in \{0,\ldots,2n\}$，$j_L, j_R \in \{-1,\ldots,2n-1\}$，$n_L \in \{0,\ldots,n\}$，并满足 $j_L = i-1$ 或 $j_R = i-1$。
> - 令 $d(-1,i) = d(i,-1) = 0$ 对所有 $i \in \{0,\ldots,2n-1\}$（桌端没有 hatred）。
>
> **2. Relate**
>
> - 猜 guest $i$ 坐在右边还是左边。
> - 挨着 $j_L$ 坐要付 hatred $d(i,j_L)$；挨着 $j_R$ 坐要付 $d(i,j_R)$。
>
> ```math
> x(i,j_L,j_R,n_L) = \min \begin{cases} d(i,j_L) + x(i+1,\ i,\ j_R,\ n_L - 1) & \text{if } n_L > 0 \\ d(i,j_R) + x(i+1,\ j_L,\ i,\ n_L) & \text{if } (n-i) - n_L > 0 \end{cases}
> ```
>
> **3. Topo：** 子问题 $x(i,j_L,j_R,n_L)$ 只依赖严格更大的 $i$，故 acyclic。
>
> **4. Base：** 对所有 $j_L, j_R \in \{0,\ldots,2n\}$，$x(2n, j_L, j_R, 0) = 0$（没有 guest 就没有 hatred）。
>
> **5. Original：** $x(0,-1,-1,n)$，即恭敬安置全部 guest 时相邻 guest 的最小 hatred 之和。
>
> **6. Time**
>
> - 子问题个数：虽然有四个参数，但满足 $j_L = i-1$ 或 $j_R = i-1$ 的子问题只有 $O(n^3)$ 个；
> - 每个子问题工作量 $O(1)$，故总时间 $O(n^3)$。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 7，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸写更长的解答，但务必在题目所在页写上「Continued on S1」（对应 S2–S7）。原文附 7 张同样格式的草稿页，此处合并记录一次，版面结构按原文保留 S1–S7。

### 常见错误汇总（分布在 S1 各页）

**Problem 5：**

- 没有删除 sighting 数为零的 records 或 zone；
- 没有处理某个 key 在 data structure 中存在与否；
- algorithm 与 zone 数成线性，或者根本没考虑 zone；
- 忘了对 dynamic hash table 的 operations 声明 amortized；
- 混淆 Sequence / Set AVL Trees，或混淆 dynamic / direct-access arrays；
- 没有正确维护「每个 species 在每个 zone 的 sighting 数」。

**Problem 8：**

- 能正确求出每种颜色内部的最短路，但没有把它们正确接起来；
- 假设从 $s$ 到 $t$ 的最优路径经过离 $s$ 最近的 green 顶点；
- 在 red 图或 green 图上求 APSP（低效）；
- 试图对可能有环的图套用 DAG relaxation；
- 假设 $|V| = |E|$ 就说明图至多有一个环（只有连通时才成立）。

**Problem 9：**

- 维护 used items 的子集（状态指数级）；
- 对依赖约束的 relation 用了无约束的子问题；
- 解 decision problem 而非 counting problem（或用 max 而不是 sum）；
- 漏掉 base case。

**Problem 10：**

- 没有确保女王两侧各坐 $n$ 位 guest；
- 没有跟踪两端（leftmost / rightmost）的 guest；
- 定义了 $\Theta(n^3)$ 个参数彼此不独立的子问题；
- 维护 used items 的子集（状态指数级）。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
