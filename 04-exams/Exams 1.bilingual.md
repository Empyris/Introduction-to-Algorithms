# 6.006 Final（期末考）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册（quiz booklet）。请先读完整页的 instructions（说明）。
- quiz（考试）开始后，请在这本试题册的**每一页顶端**写上你的名字。
- 你有 180 分钟，满分 180 分。不要在任何一道题上停留太久。先把所有题目浏览一遍（skim），再按「最容易推进」的顺序动手。
- 允许携带三张双面 letter-sized（信纸尺寸）的 handwritten notes（手写笔记）。不允许使用 calculators（计算器）、cell phones（手机），也不允许使用其他 programmable 或 communication devices（可编程设备或通讯设备）。
- 请把解答写在题目预留的空白处（space provided）。答题页会被扫描并按题拆分后分别评分。如果空白不够，请写「Continued on S1」（或 S2、S3、S4、S5、S6、S7），然后把解答续写在考试末尾对应的 scratch page（草稿页）上。
- 不要把时间与纸张浪费在重新推导 lecture（讲座）、recitation（习题课）或 problem sets（习题）里已经学过的事实上，直接引用即可。
- 写 algorithm（算法）时，用清楚的英文描述就够，不要求 pseudo-code（伪代码）。但你必须论证 algorithm 的 correctness（正确性），并分析它的 asymptotic running time（渐近运行时间）。即使你的 algorithm 没有达到题目要求的 bound（界），只要它是 correct 的，低效解也能拿到 partial credit（部分分数）。
- 仔细看每道题的 instructions。视题目而定，不完整的答案也可能得到 partial credit。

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

> 原文该表为合并单元格排版，文字层抽出时 Parts 与 Points 两列被压成一列；上表按每行两个数字的语义还原，属推定对齐（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页（cover page）上写下你的名字与 email 地址。

**（b）[1 point]** 在每一页的顶端写下你的名字。

---

## Problem 2. [40 points] Decision Problems（判定题，10 parts）

对下面每个问题，圈出 T（True）或 F（False），并在预留方框里简述理由（一句话或一张图就够）。每题 4 分：2 分给答案，2 分给 justification（理由）。如果答案与理由都空着，得 1 分。

**（a）** T　F　$2^{2n} \in \Theta(2^n)$。

**（b）** T　F　若 $T(n) = \frac{9}{4}\,T\!\left(\tfrac{2}{3}n\right) + n^2$ 且 $T(1) = \Theta(1)$，则 $T(n) = O(n^2)$。

**（c）** T　F　在一个初始为空的 data structure（数据结构）上，把一个 amortized $O(1)$ 的 operation（操作）执行 $n$ 次，worst-case（最坏情况）耗时为 $O(n)$。

**（d）** T　F　给定一个含 $n$ 个 comparable items（可比较元素）的 array $A$，用 merge sort 对 $A$ 排序。排序过程中，$A$ 里每个 item 都只与 $O(\log n)$ 个其他 item 做过 comparison（比较）。

**（e）** T　F　给定一个存有 $n$ 个 comparable keys（可比较键）的 binary min-heap（二叉最小堆），可以在 $O(n)$ 次 comparisons 之内建出一棵装同样 items 的 Set AVL Tree。

**（f）** T　F　给定有向图（directed graph）$G = (V, E)$，从顶点 $s \in V$ 出发跑 breadth-first search（广度优先搜索）。在处理某个顶点 $u$ 的过程中，若某个 $v \in \mathrm{Adj}^{+}(u)$ 已经被处理过，则 $G$ 含有一个 directed cycle（有向环）。

**（g）** T　F　在带权图（weighted graph）$G = (V, E, w)$ 上从顶点 $s \in V$ 跑 Bellman-Ford。若存在 witness（见证点）$v \in V$，即 $\delta_{|V|}(s, v) < \delta_{|V|-1}(s, v)$，则 $v$ 位于 $G$ 的一个 negative-weight cycle（负权环）上。

**（h）** T　F　把 Floyd-Warshall 与 Johnson's Algorithm 用在 weighted complete graph（带权完全图）上——即每个顶点到其他每个顶点都有一条边的图——两者求 all-pairs shortest paths（全源最短路）的 asymptotic running time 相同。

**（i）** T　F　如果存在多项式时间（polynomial time）算法求解 0-1 Knapsack（0-1 背包），那么也存在多项式时间算法求解 Subset Sum（子集和）。

**（j）** T　F　假设某个 decision problem（判定问题）$A$ 存在 pseudopolynomial-time（伪多项式时间）算法求解。若 $\mathrm{P} \ne \mathrm{NP}$，则 $A$ 不可在多项式时间内求解。

---

## Problem 3. [24 points] Sorting Sorts（各种排序）

**（a）[12 points]** 整数 array $A$ 称为 k-even-mixed（k-偶混合），若 $A$ 中恰有 $k$ 个偶数，且 $A$ 中的奇数按 sorted order（已排好序）出现。给定一个含 $n$ 个 distinct integers（互异整数）的 k-even-mixed array $A$，其中 $k = \lceil n / \lg n \rceil$，请描述一个 $O(n)$ 时间的 algorithm 对 $A$ 排序。

**（b）[12 points]** 设 $A$ 是 $n$ 个正整数 pair（对）$(x_i, y_i)$ 构成的 array，且对所有 $i \in \{0, \ldots, n-1\}$ 有 $x_i, y_i < n^2$。pair $(x, y)$ 的 power（幂值）定义为整数 $x + ny$。请描述一个 $O(n)$ 时间的 algorithm，把 $A$ 中的 pairs 按 power 递增排序。

---

## Problem 4. [14 points] Pythagorean Quad（毕氏四元组）

[Figure 1：原文此处为一幅直角三角形示意图，三个直角边分别标 $a$、$b$、$c$，斜边标 $d$，用来直观呈现 $d^2 = a^2 + b^2 + c^2$ 的四元组构造。原图为矢量插图，文字层抽取不到内容，此处以文字描述保留其结构]

Pythagorean Quad 由四个整数 $(a, b, c, d)$ 构成，满足

```math
d = a^2 + b^2 + c^2
```

给定一个含 $n$ 个 distinct positive integers（互异正整数）的 array $A$，请描述一个 $O(n^2)$ 时间的 algorithm，判定 $A$ 中是否存在四个整数构成 Pythagorean Quad，其中 $A$ 里的整数允许在这个 Quad 里重复出现。请说明你的 running time 属于 worst-case、expected 还是 amortized（可以多选）。

---

## Problem 5. [20 points] Animal Counting（动物计数）

PurpleRock Park 是一片 wildlife reserve（野生动物保护区），被划分为若干 zone（分区）。每个 zone 有一位 park ranger（巡护员），随时间记录不同 species（物种）动物的 current sightings（当前目击记录）。旧的 sighting 会被定期从 database（数据库）中移除。若在公园任一单个 zone 的 current records 中，species $s$ 的 sighting 数至少为 100，则称 species $s$ 是 common（常见）的。

请描述一个 database 来存储 animal sightings，支持以下四个 operations，其中 $n$ 是 operation 发生时 database 中已存的 sighting 数。请说明你的 running time 属于 worst-case、expected 还是 amortized。

| Operation | 语义 | 时间要求 |
|---|---|---|
| `initialize()` | 初始化一个空 database | $O(1)$ |
| `add sighting(s, i)` | 记录 species $s$ 在 zone $i$ 的一条最新 sighting | $O(\log n)$ |
| `remove oldest()` | 移除 database 中存储的最旧的一条 sighting | $O(\log n)$ |
| `is common(s)` | 基于尚未被移除的 sightings，返回 species $s$ 是否为 common | $O(1)$ |

---

## Problem 6. [14 points] Limited Connections（受限连通）

对任意 weighted graph $G = (V, E, w)$ 与整数 $k$，定义 $G_k$ 为：把 $G$ 中所有 weight 大于或等于 $k$ 的边全部删掉后得到的图。

给定一个 connected undirected weighted graph（连通无向带权图）$G = (V, E, w)$，其中每条边的 weight 都是 unique integer（互异整数），请描述一个 $O(|E| \log |E|)$ 时间的 algorithm，求出使 $G_k$ **不连通** 的最大 $k$ 值。

---

## Problem 7. [14 points] On the Street（在路上）

好友 Dal 与 Sean 想开车横跨全国，从 Yew Nork 到 Fan Sancrisco：白天在城市之间开车，每晚在某个城市住 hotel（旅馆）。全国共有 $n$ 个城市。对每个城市 $c_i$，Dal 与 Sean 整理了：

- 在城市 $c_i$ 的 hotel 住一晚所需的正整数 expense（费用）$h(c_i)$；
- 一个 list $L_i$，列出从城市 $c_i$ 出发、一天之内可以开到的至多 10 个其他城市，并对每个 $c_j \in L_i$ 给出从 $c_i$ 直接开到 $c_j$ 所需的正整数 expense $g(c_i, c_j)$。

请描述一个 $O(nd)$ 时间的 algorithm，判定 Dal 与 Sean 能否在至多 $d$ 天之内从 Yew Nork 开到 Fan Sancrisco，且沿途总 expense 不超过 $b$。

---

## Problem 8. [18 points] RGB Graph（RGB 图）

设 $G = (V, E, w)$ 是 weighted directed graph（带权有向图）。设 $c : V \to \{r, g, b\}$ 把每个顶点 $v$ 指派到一个颜色 $c(v)$，分别代表 red、green、blue。对 $x \in \{r, g, b\}$，

- 记 $V_x$ 为颜色为 $x$ 的顶点集合，即 $V_x = \{v \in V \mid c(v) = x\}$；
- 记 $E_x$ 为从 $V_x$ 中顶点发出的边集合，即 $E_x = \{(u, v) \in E \mid u \in V_x\}$。

假设图 $G$ 与着色 $c$ 具有以下性质：

1. $E$ 中每条边要么连接两个同色顶点，要么从 red 顶点指向 green 顶点，要么从 green 顶点指向 blue 顶点。
2. $|V_r| = |E_r| = O(|V|)$，且 $E_r$ 中的边具有相同的正整数 weight $w_r$。
3. $|V_g| = |E_g| = O(|V|^{0.99})$，且 $E_g$ 中的边具有非负整数 weights。
4. $|V_b| = |E_b| = O(\sqrt{|V|})$，且 $E_b$ 中的边可以具有正整数或负整数 weights。

给定 $G$、$c$、一个 red 顶点 $s \in V_r$ 与一个 blue 顶点 $t \in V_b$，请描述一个 $O(|V|)$ 时间的 algorithm 计算 $\delta(s, t)$，即从 $s$ 到 $t$ 的任意 path（路径）的最小 weight。

---

## Problem 9. [16 points] Separated Subsets（分离子集）

对任意整数集合 $S$ 与任意正整数 $m$、$k$，称 $S$ 的子集 $S' \subseteq S$ 是 $(m, k)$-separated subset，若 $S'$ 的元素之和为 $m$，且对每一对 distinct integers（互异整数）$a, b \in S'$ 都有 $|a - b| \ge k$。给定正整数 $m$、$k$，以及一个含 $n$ 个 distinct positive integers 的集合 $S$，请描述一个 $O(n^2 m)$ 时间的 algorithm，统计 $S$ 的 $(m, k)$-separated subsets 的个数。

> （解本题时，你可以假设单个 machine word（机器字）足够大，能容纳 algorithm 执行过程中算出的任意整数。）

---

## Problem 10. [18 points] A Feast for Crowns（王冠之宴）

Ted Snark 正为 Southeros 的女王及她的 guests（宾客）筹办一场 feast（宴会），任务是把他们安排在一张长条 banquet table（宴会长桌）的一侧就座。

- Ted 有一份 $2n$ 位 guest 的 list，每位 guest $i$ 有一个已知的 distinct positive integer（互异正整数）$f_i$，表示该 guest 在女王心中的 favor（恩宠值）。
- Ted 必须「恭敬地」安排座位：女王必须坐在正中央，两侧各 $n$ 位 guest，并且 guests 的 favor 随着远离女王而 monotonic decreasing（单调递减）。也就是说，任何坐在 guest $i$ 与女王之间的 guest，其 favor 都必须大于 $f_i$。
- 此外，每位 guest 都憎恨其他每位 guest：对每一对 guests $i, j$，Ted 知道他们之间的正整数 mutual hatred（相互憎恨度）$d(i, j) = d(j, i)$。

给定 Ted 掌握的 guest 信息，请描述一个 $O(n^3)$ 时间的 algorithm，求出一个 respectful seating order（恭敬座次），使相邻就座 guest 之间的 mutual hatred 之和最小。正确的 $O(n^4)$ 时间算法也能获得可观的 partial credit。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 7，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

原文在正文之后附有 7 张同样格式的草稿页 S1–S7，每页文字相同：若答题空白不够，可用这张纸写更长的解答，但务必在题目所在页写上「Continued on S1」（对应 S2–S7）。此处合并记录一次，版面结构按原文保留 S1–S7 共 7 页。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
