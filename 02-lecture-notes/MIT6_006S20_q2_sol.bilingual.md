<!-- ===== p1 ===== -->

# Solution: Quiz 2（Quiz 2 解答）

> **来源注**：MIT 6.006 *Introduction to Algorithms*（Spring 2020），**Quiz 2 官方解答**；Instructors: Erik Demaine, Jason Ku, and Justin Solomon。原件 11 页，其中第 8–10 页为 Scratch Paper（草稿纸，正文已注明不可撕下），第 11 页为 MIT OpenCourseWare 版权页。以下页眉 `6.006 Solution: Quiz 2  Name` 与页脚版权信息不再重复。
>
> **原件缺陷记录**：Problem 6 的收尾公式把起点与终点写成了 $a$、$b$ 两个从未定义的字母（应为本节的 $s$、$t$），属于排版占位符残留，详见该题末尾的 † 标注。其余题目未发现数学错误。

---

## [section] 封面与考试须知

**Quiz 2** 满分 90 分，限时 90 分钟。

- 未接到指示前不要打开本册；读完整页须知。
- 开考后，在**每一页**顶部写姓名。
- 可携带两张双面 letter 尺寸的**手写笔记**；不允许 calculator（计算器）、手机或任何可编程 / 通信设备。
- 解答写在指定位置，页面会被扫描并拆开批改；空间不够时写 “Continued on S1”（或 S2、S3），再到册末对应的草稿页续写。
- **不要**重新推导课上、recitation 或 problem set 已学过的结论，直接引用即可。
- 写 algorithm 时，清晰的英文描述就足够，不要求 pseudo-code（伪代码）；但必须论证算法正确，并分析 asymptotic running time（渐近运行时间）。即使算法达不到要求的界，正确但低效的解答仍可能得部分分。

### 分值表

| Problem | Parts | Points |
|---|---|---|
| 1: Information | 2 | 2 |
| 2: Exact Edges | 1 | 16 |
| 3: Color Cost | 1 | 18 |
| 4: Orkscapade | 1 | 18 |
| 5: Count Cycles | 1 | 18 |
| 6: Bellham's Fjord | 1 | 18 |
| **Total** | | **90** |

---

<!-- ===== p2 ===== -->

## [problem] Problem 1. [2 points] Information（信息填写，2 个 parts）

**(a) [1 point]** 在封面页写你的姓名与邮箱。

> **[solution]** OK!

**(b) [1 point]** 在每一页顶部写你的姓名。

> **[solution]** OK!

> **点评**：这两问是**行政性**得分项，不是算法题。它出现在官方解答里，恰好说明 6.006 的评分表格里存在「零技术内容」的 2 分——考试设计上用来抵消「忘了写名字导致整卷无法归属」的风险。

---

<!-- ===== p3 ===== -->

## [problem] Problem 2. [16 points] Exact Edges（恰好 k 条边）

给定一张带权有向图 $G = (V, E, w)$，edge weight（边权）可正可负；再给定一个特定顶点 $v \in V$。描述一个 $O(k|E|)$ 时间的 algorithm，返回**包含顶点 $v$、且恰好有 $k$ 条边**的任意 cycle（环）的最小权值；若不存在这样的 cycle，则报告不存在。注意 cycle 允许重复顶点与重复边。

> **[solution]** 分四步：先剪枝把图缩到 $v$ 的可达部分，再做**分层图（layered graph）**展开，然后证明分层图与「恰好 $k$ 条边的 cycle」一一对应，最后在 DAG 上线性时间求 SSSP。

### 第 1 步：可达性剪枝

假设 $G$ 中所有顶点都从 $v$ 可达，于是 $|V| = O(|E|)$。若不成立，先对 $v$ 跑一次 BFS 或 DFS 求 single-source reachability（单源可达性），用 $O(|E|)$ 时间把 $G$ 替换成「从 $v$ 可达的子图」。

> 这一步不能省：后文的复杂度是 $O(k|E|)$；若图里有大量与 $v$ 无关的顶点，$(k+1)|V|$ 这一项会脱离 $|E|$，界的写法就不再成立。

### 第 2 步：构造分层图 $G' = (V', E')$

- 对每个顶点 $v \in V$，放 $k+1$ 个副本：$v_i$，其中 $i \in \{0, \ldots, k\}$；
- 对每条边 $(u, v) \in E$，放 $k$ 条边：$(u_{i-1}, v_i)$，其中 $i \in \{1, \ldots, k\}$。

**规模记账**：

```math
|V'| = (k+1)|V| = O(k|E|), \qquad |E'| = k|E|
```

图 $G'$ 共 $k+1$ 层，第 $i$ 层是 $\{v_i : v \in V\}$。

### 第 3 步：一一对应（correctness 的核心）

**方向一（cycle → path）**：设 $C$ 是 $G$ 中经过 $v$、恰有 $k$ 条边的 cycle（作为 closed walk 看待，允许重复顶点 / 边）：

```math
C = (x_0 = v,\ x_1,\ x_2,\ \ldots,\ x_{k-1},\ x_k = v)
```

把它映射到 $G'$ 中的路径

```math
v_0 \to x_{1,1} \to x_{2,2} \to \cdots \to x_{k-1,k-1} \to v_k
```

第 $j$ 条边是 $(x_{j-1}, x_j)$ 在第 $j$ 层的副本，所以每一步都合法；路径从 $v_0$ 出发、到 $v_k$ 结束，边数恰为 $k$，权值与 $C$ 完全相同（每条边只换了副本，权没变）。

**方向二（path → cycle）**：任取 $G'$ 中从 $v_0$ 到 $v_k$ 的路径。因为每条边都把下标 $i$ 增加 $1$，路径的层号必须是 $0, 1, 2, \ldots, k$，一步不多一步不少；于是它恰有 $k$ 条边。把每个副本 $u_i$ 投回 $u$，得到的是一条从 $v$ 出发、走 $k$ 条边回到 $v$ 的 closed walk，即 $G$ 中含 $v$ 的 cycle，权值相同。

两个方向合起来：**$G'$ 中 $v_0$ 到 $v_k$ 的路径权值集合 = $G$ 中经过 $v$、恰含 $k$ 条边的 cycle 权值集合**。于是最小值也相等。

### 第 4 步：在 DAG 上求 SSSP

$G'$ 中每条边都让下标严格增加，所以 $G'$ 是 **DAG（directed acyclic graph，有向无环图）**。对 DAG 求 SSSP 用 **DAG Relaxation（DAG 松弛）**：按 topological order（拓扑序）处理顶点，对每个顶点松弛其全部出边，总时间与 $G'$ 的规模成线性。

> 这里**不需要**非负边权：DAG 的拓扑序保证每个顶点被处理时其距离已最终确定，负权不会破坏这一点。这也正是本题必须用分层 + DAG、而不能直接用 Bellman-Ford 的原因（后者要 $O(|V'||E'|)$）。

因此从 $v_0$ 跑 DAG Relaxation，返回 $\delta(v_0, v_k)$ 即可。总时间：

```math
O(|V'| + |E'|) = O(k|E|)
```

加上第 1 步剪枝的 $O(|E|)$，总计仍为 $O(k|E|)$。

### Common Mistakes（常见错误）

- 在有向图里用 BFS 检测 cycle（**必须用 DFS**）；
- 试图枚举所有长度 $k$ 的路径或 cycle（可能是指数级）；
- 用 Bellman-Ford 但不删掉 zero-weight edge（零权边），于是可能只用了少于 $k$ 条边就「提前到达」；
- 找的是 $k-1$ 条边的 cycle 而不是 $k$ 条；
- 去求负权 cycle（**看错题**：题目要的是「恰好 $k$ 条边」的 cycle，不要求负权）；
- 不做 reachability 剪枝，直接把整张图分层。

---

<!-- ===== p4 ===== -->

## [problem] Problem 3. [18 points] Color Cost（颜色代价）

图的 **3-color labeling（三色标号）** 把每条边映射为 red、green 或 blue 之一。一条 3-color labeled path 的 **color cost（颜色代价）**定义为：路径的权值，**再加上每次换色时的正整数** $w_c$。

例如下图有四个顶点 $\{a, b, c, d\}$：蓝色边 $(a, b)$ 权 $w_1$，红色边 $(b, c)$ 权 $w_2$，另一条蓝色边 $(c, d)$ 权 $w_3$。路径 $(a, b, c, d)$ 的 color cost 为 $w_1 + w_2 + w_3 + 2w_c$，因为途中换了两次颜色。

```text
[Figure 1：a --(blue, w1)-- b --(red, w2)-- c --(blue, w3)-- d]
```

给定连通、带权、无向图 $G = (V, E, w)$（所有 edge weight 为正），以及 3-color labeling $c : E \to \{\text{red}, \text{green}, \text{blue}\}$，再给定 $s, t \in V$。描述一个高效 algorithm，返回从 $s$ 到 $t$ 的 color cost 最小的路径。（「高效」的意思是：正确且更快的算法得分更高。）

> **[solution]** 分三步：把「颜色状态」编码进顶点，把「换色」编码成一条权为 $w_c$ 的边，再用 Dijkstra 求解。

### 第 1 步：构造状态图 $G' = (V', E')$

- **顶点副本**：对每个顶点 $v \in V$，放 3 个顶点 $v_i$，其中 $i \in \{\text{red}, \text{green}, \text{blue}\}$。语义是：**以颜色 $i$ 的边到达 $v$**。
- **vertex-edges（换色边）**：对每个 $v \in V$，放 3 条无向边，权均为 $w_c$：

```math
\{v_{\text{red}}, v_{\text{blue}}\}, \quad
\{v_{\text{green}}, v_{\text{red}}\}, \quad
\{v_{\text{blue}}, v_{\text{green}}\}
```

- **edge-edges（原边副本）**：对每条无向边 $\{u, v\} \in E$，设其权为 $w$、颜色为 $c(u, v)$，放一条无向边

```math
\{u_{c(u,v)},\ v_{c(u,v)}\}
```

权为 $w$。

**规模记账**：

```math
|V'| = 3|V|, \qquad |E'| = 3|V| + |E|
```

### 第 2 步：为什么这个构造正确

考虑 $G'$ 中从 $s_i$ 到 $t_j$（$i, j \in \{\text{red}, \text{green}, \text{blue}\}$）的任意一条路径。

- 每当路径经过一条 **edge-edge**，它在原图中就沿着对应的边前进，**颜色不变**（副本下标与边颜色相同），并付出该边的权 $w$；
- 每当路径经过一条 **vertex-edge**，它在原图中**没有移动**（仍在同一个顶点 $v$），只是把副本下标从一种颜色换到另一种颜色，并付出 $w_c$。

所以：一条 $G'$ 路径投影回 $G$，得到一条从 $s$ 到 $t$ 的 path；它的总权值 = **原路径的边权和 + $w_c \times$ 换色次数** = 该 path 的 color cost。

反过来，任取 $G$ 中一条带颜色的 path，逐段映射到 $G'$：同色段走 edge-edge，换色处走一条 vertex-edge，就得到一条从 $s_{i}$ 到 $t_{j}$（$i$、$j$ 为两端边的颜色） 的路径，权值同样是 color cost。

于是

```math
\min_{i, j} \delta_{G'}(s_i, t_j)
=
\min\{\text{color cost of } s \to t \text{ paths in } G\}
```

### 第 3 步：求值

对三个源点 $s_{\text{red}}, s_{\text{green}}, s_{\text{blue}}$ 各跑一次 **SSSP（single-source shortest path，单源最短路）**，每次取到所有 $t_j$ 的最小值；三次中的最小值即答案。再由 parent pointers（父指针）恢复具体路径（课上讲过做法）。

$G'$ 上所有边权为正（$w \gt 0$ 且 $w_c \gt 0$），可用 **Dijkstra**：

```math
O\bigl(|V'| + |E'| + |V'| \log |V'|\bigr)
=
O\bigl(|E| + |V| \log |V|\bigr)
```

> 三次 Dijkstra 只让常数变成 3，不改变渐近界。

### 两条优化备注（原文 Note）

- 可以用一个 **supernode（超节点）** 连到三个 $s_i$（零权边），只跑一次 Dijkstra，省掉 3 倍常数；但**只省常数因子**，不改变 $O(|E| + |V| \log |V|)$。
- 也可以不加 vertex-edges：对每条原边，加 3 条**有向**边、权重按颜色差调好；但这些边必须**指向与对应边同色的顶点副本**，否则换色代价会被算错或漏算。

### Common Mistakes（常见错误）

- 试图直接改写 Dijkstra 去「记住状态」——Dijkstra 的正确性依赖「顶点一旦 settled 就最终确定」；把颜色塞进 Dijkstra 的内部状态而不同时扩充图，会破坏这个不变量；
- 找不到（或找错）该从哪个源点跑 SSSP；
- 在复制图里把边的权或方向设错（尤其是把换色边设成有向、或漏掉某对颜色）。

---

<!-- ===== p5 ===== -->

## [problem] Problem 4. [18 points] Orkscapade（兽人远征）

Ranger Raargorn 要把一封信从家乡 Tina's Mirth 送到 Riverdell，但 Midgard 的城镇已被 $k$ 个 Orks（兽人）占据。她有一张地图：$n$ 个城镇、$3n$ 条道路，每条道路双向连接一对城镇。侦察兵已确定每个城镇 $i$ 驻扎的 Orks 数 $r_i \ge 1$（**每个城镇至少一个**）。描述一个 $O(k)$ 时间的 algorithm，找一条从 Tina's Mirth 到 Riverdell、**沿途城镇遇到的 Orks 总数最少**的路径。较慢但正确的算法可得部分分，例如 $O(k \log k)$ 或 $O(nk)$。

> **[solution]** 关键观察：本题的「代价」挂在**顶点**上，不是挂在边上。把顶点权**展开成一条链**，就能把它转成标准的 unweighted shortest path。

### 第 1 步：构造图 $\hat{G} = (\hat{V}, \hat{E})$

- **顶点链**：对每个城镇 $v$，用 $r_v$ 个顶点 $v_1, \ldots, v_{r_v}$ 串成一条链，边为

```math
(v_i, v_{i+1}) \quad \text{for all } i \in \{1, \ldots, r_v - 1\}
```

全部是**无权有向边**。

- **道路边**：对每条连接城镇 $u$ 与 $v$ 的道路，放两条无权有向边

```math
(u_{r_u}, v_1), \qquad (v_{r_v}, u_1)
```

### 第 2 步：为什么这样计数正确

从 $u_1$ 走到 $v_1$（即「进入城镇 $v$」）时，必须先走完 $u$ 的链到 $u_{r_u}$，再跨过道路边到 $v_1$；这一程共

```math
(r_u - 1) + 1 = r_u
```

条边，正好等于城镇 $u$ 的 Orks 数。到达 $v$ 之后，再在 $v$ 的链里走 $r_v - 1$ 步到 $v_{r_v}$，为离开 $v$ 做准备。

> **† 原文两处细节**：
>
> 1. 官方解答写的是 "going from $u_1$ to $v_1$ requires traversing $r_v$ edges in $G$"——按构造，从 $u_1$ 到 $v_1$ 走的是 **$u$ 的链**，所以是 $r_u$ 条边，不是 $r_v$。原文把下标写反了。
> 2. 若把整条 $s_1 \to t_{r_t}$ 路径的边数逐段相加，得到的是 $\sum_{v \in P} r_v - 1$，而不是 $\sum r_v$：每个城镇贡献 $r_v - 1$ 条链内边，$m$ 个城镇之间有 $m-1$ 条道路边，合计 $(\sum r_v - m) + (m - 1) = \sum r_v - 1$。也就是说，BFS 距离 = 沿途 Orks 总数 **减 1**。这个偏移对所有 $s \to t$ 路径都是同一个常数，**不改变 argmin**，所以算法给出的路线仍然正确；但「边数等于 Orks 数」这句话严格说不成立。

### 第 3 步：规模与复杂度

```math
|\hat{V}| = \sum_{v} r_v = k
```

```math
|\hat{E}| = 2(3n) + \sum_{v} (r_v - 1) = 6n + k - n = 5n + k
```

因为每个城镇至少一个 Ork，$k \ge n$，所以 $|\hat{V}|, |\hat{E}|$ 都是 $O(k)$。

从 $s_1$ 到 $t_{r_t}$ 跑一次 **BFS**（所有边无权），时间 $O(|\hat{V}| + |\hat{E}|) = O(k)$；再沿 parent pointers 回推出经过的城镇序列。

### Common Mistakes（常见错误）

- 不把顶点权转成有向边，或者根本没有把图定义清楚；
- 把权**展开到每条边上**，导致 $O(nk)$ 的膨胀——例如一个城镇有 $\Theta(k)$ 个 Orks、又连着 $\Theta(n)$ 条道路时，每条路都要复制一份权；
- 想用 Dijkstra 却又没做改造，声称得到 $O(k \log k)$；
- 顶点权展开错：把链写成 $r_i$ 条边（应为 $r_i - 1$ 条）；
- 在 BFS / DFS tree 里找最短路（树上的路径不一定是原图的 shortest path）。

---

<!-- ===== p6 ===== -->

## [problem] Problem 5. [18 points] Count Cycles（数负环）

**cycle-sparse graph（环稀疏图）**指这样的带权有向简单图 $G = (V, E, w)$：对每个顶点 $v \in V$，$v$ 从**至多一个** simple negative-weight cycle（简单负权环）可达。给定一张 cycle-sparse 图，描述一个 $O(|V|^3)$ 时间的 algorithm，返回 $G$ 中负权 cycle 的个数。

> 脚注：一个 cycle 是 **simple（简单的）**，当且仅当它经过任何顶点至多一次。

> **[solution]** 分四步：加超节点跑一次 Bellman-Ford，用 $-\infty$ 标出「被负环污染」的顶点，把这些顶点按原图邻接关系合并，最后数连通分量。

### 第 1 步：用 Bellman-Ford 标出污染区

构造 $G'$：在 $G$ 上加入一个 **supernode（超节点）** $x$，并对每个 $v \in V$ 加一条零权有向边 $(x, v)$。

从 $x$ 在 $G'$ 上跑 **Bellman-Ford**，得到每个 $v$ 的 $\delta(x, v)$。

> 加 $x$ **既不新增也不删除任何 cycle**（$x$ 没有入边，回不到 $x$），所以 $G'$ 的负环 == $G$ 的负环。

**判定 1**：对每个 $v \in V$，

```math
\delta(x, v) = -\infty
\quad\Longleftrightarrow\quad
\text{reachable from a negative cycle of } G
```

理由：$x$ 到所有顶点零权可达，所以 $v$ 的负环污染 ⟺ 存在一条 $x \to \cdots \to$（环）$\to \cdots \to v$ 的 walk 可以无限降低权值 ⟺ 最短距离无下界。

### 第 2 步：同一负环的顶点必然相邻

**判定 2**：对任意有向边 $(u, v)$，若

```math
\delta(x, u) = \delta(x, v) = -\infty
```

则 $u$ 与 $v$ 由**同一个** simple negative-weight cycle 可达。

逐步验证：

1. $v$ 从 $u$ 可达（因为有边 $(u, v)$）；
2. $u$ 从某个负环 $C_u$ 可达，于是 $v$ 也从 $C_u$ 可达；
3. 但题设保证 $v$ 从**至多一个** simple 负环可达，所以 $C_u$ 就是 $v$ 的那个负环。

也就是说，污染区里的一条边，把两端锁在同一个负环上。

### 第 3 步：构造 $G''$ 并数连通分量

只保留 $\delta(x, v) = -\infty$ 的顶点 $v$。在 $G''$ 中，若 $u, v$ 在 $G$ 里**共享**一条有向边（即 $(u, v) \in E$ 或 $(v, u) \in E$），就加一条**无向边** $\{u, v\}$。

**结论**：$G''$ 的 **connected components（连通分量）数 = $G$ 的负权 cycle 数**。

论证两头：

- **每个负环至少贡献一个分量**：simple 负环上的顶点全在污染区；环上相邻顶点在 $G$ 中有边，因此在 $G''$ 中相连。故整个环落在一个分量里。
- **每个分量至多对应一个负环**：若一个分量里有两个不同的负环 $C_1, C_2$，由于分量连通，存在一条 $G''$ 路径把 $C_1$ 的某顶点连到 $C_2$ 的某顶点；路径上的每条边都来自 $G$ 的一条有向边，其两端同属一个负环。沿路径归纳，$C_1$ 与 $C_2$ 被迫是同一个环——与「不同」矛盾。

所以分量与负环一一对应，用 **Full-BFS 或 Full-DFS** 数分量即可。

> 原文措辞是 "if they share a directed edge in $G$"；实现上就是把 $G$ 的每条有向边当作一条无向边加入 $G''$。这里**不需要**区分方向，因为只数连通性。

### 第 4 步：复杂度

| 步骤 | 时间 |
|---|---|
| 构造 $G'$（加超节点与 $|V|$ 条零权边） | $O(|V| + |E|)$ |
| Bellman-Ford（$|V|$ 轮、每轮扫 $|E|$ 条边） | $O(|V||E|)$ |
| 构造 $G''$ | $O(|V| + |E|)$ |
| Full-BFS / Full-DFS 数连通分量 | $O(|V| + |E|)$ |

总计：

```math
O(|V||E|) = O(|V|^3)
```

最后一步用到了简单图的界 $|E| = O(|V|^2)$。

### Common Mistakes（常见错误）

- 描述算法时精度不够（本题 18 分，评分主要看「构造 + 论证」是否说清）；
- 试图枚举所有路径或 cycle（可能指数级）；
- 反复跑 Bellman-Ford，得到 $|V| \cdot O(|V||E|) = O(|V|^4)$；
- 直接断言 $|E| = O(|V|)$（一般图不成立；这里只对**简单图**有 $|E| = O(|V|^2)$）；
- 把 connected components（连通分量）与 strongly connected components（强连通分量，SCC）混为一谈。

---

<!-- ===== p7 ===== -->

## [problem] Problem 6. [18 points] Bellham's Fjord（贝尔汉姆的峡湾）

Gralexandra Bellham 想开电动车从挪威的 $s$（Oslo）到峡湾景点 $t$。她有 $n$ 个地点的地图，以及 $O(n)$ 条单向道路。

- 每个地点 $x$ 标有海拔高度 $h(x)$（整数，可正可负）。
- 车有 regenerative braking（动能回收），下坡时能发电。每条从 $x$ 到 $y$ 的道路标有整数能量 $J(x, y)$：正表示消耗，负表示发电。
- 由物理定律，$J(x, y)$ **严格大于** $x$、$y$ 之间的势能差：

```math
J(x, y) \gt m \cdot g \cdot (h(y) - h(x))
```

其中 $m$ 是车质量，$g$ 是重力加速度。

电池容量很大：$b \gt 2nk$，$k$ 是所有道路 $|J(x, y)|$ 的最大值。假设她以**半容量** $\lfloor b/2 \rfloor$ 出发，描述一个 $O(n \log n)$ 时间的 algorithm，求出她到达 $t$ 时电池里**最多**能有多少能量。较慢但正确的算法可得部分分，例如 $O(n^2)$。

> **[solution]** 分五步：先把问题写成带权图上的最短路，再证明最短路一定 simple（因此不会中途没电或超容量），然后用 vertex potential（顶点势函数）把负权边重赋权成正权，最后跑 Dijkstra。

### 第 1 步：图模型

构造有向图 $G$：$n$ 个地点各一个顶点；每条道路 $u \to v$ 对应一条有向边 $(u, v)$，权为 $J(u, v)$。

若只看权值，$\lfloor b/2 \rfloor$ 减去 $s \to t$ 的**最小权路径**就是到达 $t$ 时的最大剩余能量——**前提**是她途中既不会把电用穿、也不会超过容量。第 2 步证明这个前提自动成立。

### 第 2 步：所有有向 cycle 权为正 ⟹ 最短路 simple

设 $G$ 中任意有向 cycle 为

```math
C = (c_0, c_1, \ldots, c_{k-1}, c_k = c_0)
```

它的权为

```math
\sum_{i=1}^{k} J(c_{i-1}, c_i)
\gt
\sum_{i=1}^{k} m g \bigl(h(c_i) - h(c_{i-1})\bigr)
```

右边是一个 **telescoping sum（望远镜和）**：

```math
\sum_{i=1}^{k} \bigl(h(c_i) - h(c_{i-1})\bigr)
= h(c_k) - h(c_0) = 0
```

所以 $C$ 的权严格大于 $0$。

> 这一步用了每条边的严格不等式，且把它们逐项相加（有限个严格不等式相加仍严格）。

**推论**：任何最小权 $s \to t$ 路径必然 simple（若含环，删掉该环会严格降低权值，矛盾）。

### 第 3 步：simple path 不会越界

$G$ 中任何 simple path 至多 $n - 1$ 条边，所以其权值的绝对值至多

```math
(n - 1)k \lt b/2
```

于是对任意 simple path，剩余电量

```math
\lfloor b/2 \rfloor - w(\text{path})
```

满足

```math
0 \lt \lfloor b/2 \rfloor - w(\text{path}) \lt b
```

即**始终严格为正、且不超过容量**。因此「先求最小权路径，再算剩余电量」这个思路合法：最优路径不会因为电量约束被排除。

### 第 4 步：用势函数重赋权（Johnson 技巧）

Bellman-Ford 能在负权图上求 SSSP，但要 $O(n^2)$，太慢。观察到题目给的物理不等式正好是一个 **potential（势函数）**：定义新权

```math
w'(u, v) = J(u, v) - m g \bigl(h(v) - h(u)\bigr) \gt 0
```

**为什么保序**：对任意一条从 $a$ 到 $b$ 的路径 $P$，

```math
w'(P) = \sum_{(u,v) \in P} \Bigl(J(u,v) - m g (h(v) - h(u))\Bigr)
= w(P) - m g \bigl(h(b) - h(a)\bigr)
```

减掉的项**只依赖端点、不依赖路径**。所以任意两条 $a \to b$ 路径的 $w'$ 之差等于它们的 $w$ 之差：

```math
w'(P_1) - w'(P_2) = w(P_1) - w(P_2)
```

最短路径不变，只是整体平移。

### 第 5 步：跑 Dijkstra 并还原

在重赋权后的图 $G'$ 上从 $s$ 跑 **Dijkstra**，得到到 $t$ 的最小 $w'$ 距离 $D$。因为 $w'(P) = w(P) - mg(h(t) - h(s))$，原图上的最小权为

```math
w_{\min} = D - mg\bigl(h(t) - h(s)\bigr)
```

最终答案：

```math
\Bigl\lfloor \frac{b}{2} \Bigr\rfloor - \Bigl(D - mg\bigl(h(t) - h(s)\bigr)\Bigr)
```

> **† 原文缺陷**：官方解答在这里写成
>
> ```text
> return floor(b/2) - (D - mg(h(b) - h(a)))
> ```
>
> 其中 $a, b$ 在全文中从未定义，紧邻的上一段用的是泛指的 "from, e.g., $a$ to $b$"。按上下文，起点应为 $s$（Oslo），终点应为 $t$（峡湾），即 $mg(h(t) - h(s))$。这是模板占位符残留，不是数学内容；照抄会得到一个依赖未定义量的表达式。
>
> 另一处需要留神：同一段的 $D$ 是 $G'$ 上的距离，直接写 $D - mg(h(t)-h(s))$ 时符号方向容易搞反。用上面的等式 $w'(P) = w(P) - mg(h(t)-h(s))$ 反解最稳。

### 第 6 步：复杂度

| 步骤 | 时间 |
|---|---|
| 构造 $G$ | $O(n)$ |
| 重赋权成 $G'$ | $O(n)$ |
| Dijkstra（binary heap） | $O(n \log n)$ |
| **总计** | $O(n \log n)$ |

### Common Mistakes（常见错误）

- 直接用 Bellman-Ford，得到 $O(n^2)$（可拿一半分）；
- 用 Bellman-Ford 去「找新权值」，结果仍是 $O(n^2)$；
- 把权取成 $-J$ 而不是 $J$（符号搞反，答案变成「消耗最少」）；
- 按 $b$ 复制图（低效；$b$ 可能远大于 $n$）。

---

<!-- ===== p8-p10 ===== -->

## [section] Scratch Paper 1–3（草稿纸）

正文为空白草稿页，页眉注明 **SCRATCH PAPER 1 / 2 / 3. DO NOT REMOVE FROM THE EXAM.**，并提示：若在此续写，请在原题页面写 “Continued on S1 / S2 / S3”。

### Common Mistakes: (for Problem 6)（续）

- 直接用 Bellman-Ford，得到 $O(n^2)$ 时间算法（可拿一半分）；
- 用 Bellman-Ford 去找新权值，仍然是 $O(n^2)$ 时间；
- 把权设成 $-J$ 而不是 $J$；
- 按 $b$ 复制图（低效；$b$ 可能远大于 $n$）。

> 这四条与第 7 页正文末尾的 "Common mistakes continued on S1" 相接，是 Problem 6 的完整错误清单。

---

<!-- ===== p11 ===== -->

## [section] 版权页

MIT OpenCourseWare，<https://ocw.mit.edu>。6.006 *Introduction to Algorithms*，Spring 2020。引用材料或使用条款见 <https://ocw.mit.edu/terms>。

---

## [note] 本份解答的三条主线

**其一：状态扩张是本题集统一的手法。** Problem 2 把「已经走了几条边」放进顶点下标，Problem 3 把「当前边的颜色」放进顶点下标，Problem 4 把「城镇里还剩几个 Orks 没遇到」展开成链上的位置。三者本质相同：**原问题的状态不够用，就把隐状态显式地做进图里**；做完之后，原本非标准的约束（恰好 $k$ 条边 / 换色罚金 / 顶点权）就退化成标准的 SSSP 或 BFS。判断该扩张什么，看的是「路径的代价依赖哪些历史」——只依赖当前顶点的，普通最短路就够；依赖边数的，加层；依赖颜色的，加副本；依赖顶点权重的，展开成链。

**其二：DAG、非负权、Bellman-Ford 三者的选择有明确的判据。** Problem 2 的分层图天然是 DAG，所以负权也无所谓；Problem 3 的换色边权为正，所以 Dijkstra 可用；Problem 5 的一般有向图既非 DAG 也可能有负环，只能 Bellman-Ford。Problem 6 是这道判据的极限案例：一般图 + 负权，本应 $O(n^2)$，但物理条件 $J \gt mg\Delta h$ 恰好提供了一组势函数，把边权整体平移成正的，于是 Dijkstra 可用。**势函数不是技巧，是「存在一个函数使所有边权同时变正」这一结构条件的名字**；Johnson 算法就是把它系统化。

**其三：复杂度里每一项都要能追溯到结构。** Problem 2 的 $k|E|$ 来自 $k+1$ 层、每层 $|E|$ 条边；Problem 4 的 $O(k)$ 来自 $\sum r_v = k$ 且 $k \ge n$；Problem 5 的 $|V|^3$ 来自 $|V||E|$ 加简单图的 $|E| = O(|V|^2)$；Problem 6 的 $n \log n$ 来自一次 Dijkstra。官方解答的 Common Mistakes 里反复出现「声称 $|E| = O(|V|)$」「$O(n^2)$ 就够」这类错误，根子都是**没有把界的来源写清楚**。
