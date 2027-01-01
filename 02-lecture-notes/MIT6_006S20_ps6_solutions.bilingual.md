<!-- ===== p1 ===== -->

# Problem Set 6（第 6 次习题）· Solutions（解答）

> **来源注**：MIT 6.006 *Introduction to Algorithms*（Spring 2020），**Problem Set 6 官方解答**；Instructors: Erik Demaine, Jason Ku, and Justin Solomon。原件 8 页（第 8 页为 MIT OpenCourseWare 版权页）。以下页眉 `Problem Set 6` 与页脚版权信息不再重复。
>
> **原件缺陷记录**：Problem 6-2 的分层构造描述省略了「层间距离继承」这一步，按字面实现会使终止条件永不成立（详见该题第 3 步的 † 标注）；其余题目未发现数学错误。

---

## [section] 提交要求（原文前言）

请在提供的 $\LaTeX$ 与 Python 模板中写解答。目标是**简洁**：绕来绕去、晦涩难懂的描述即使正确也可能拿低分。

---

## [problem] Problem 6-1. [15 points] Dijkstra Practice（Dijkstra 练习）

考虑下图中的带权图 $G = (V, E, w)$，它是 acyclic（无环）的，且所有 edge weight 非负。

**(a)** 分别从顶点 $a$ 出发，在 $G$ 上跑 **DAG Relaxation** 与 **Dijkstra**。两个 algorithm 都会尝试松弛每条边 $(u, v) \in E$，但顺序不同。对每个 algorithm，按**松弛发生的先后**写出所有边的列表。若「下一个处理哪个顶点 / 哪条出边」有歧义，按字母序处理。

**(b)** 对每个 $v \in V$ 列出 $\delta(a, v)$（用任一 algorithm 的结果均可）。

```text
[Figure 1：六个顶点 a,b,c,d,e,f 的有向无环图。
  a→b 权 2；b→c 权 1；a→d 权 6；d→b 权 1；d→e 权 0；
  b→e 权 3；b→f 权 2；e→f 权 2；f→c 权 1。]
```

> **[solution]** 两个 algorithm 的 relaxation order 都是**唯一**的。

**DAG Relaxation（按拓扑序 $a, d, b, e, f, c$）**：

```text
[(a, b), (a, d), (d, b), (d, e), (b, c), (b, e), (b, f), (e, f), (f, c)]
```

**Dijkstra（按 $\delta$ 从小到大 settle：$a, b, c, f, e, d$）**：

```text
[(a, b), (a, d), (b, c), (b, e), (b, f), (f, c), (e, f), (d, b), (d, e)]
```

**最短路径距离**：

| $v$ | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ |
|---|---|---|---|---|---|---|
| $\delta(a, v)$ | 0 | 2 | 3 | 6 | 5 | 4 |

### 逐步核对：DAG Relaxation 为什么是这个顺序

拓扑序之一是 $a, d, b, e, f, c$。按此顺序，每个顶点 settle 后松弛其出边，出边按字母序：

1. $a$：出边 $(a, b), (a, d)$；
2. $d$：出边 $(d, b), (d, e)$；
3. $b$：出边 $(b, c), (b, e), (b, f)$；
4. $e$：出边 $(e, f)$；
5. $f$：出边 $(f, c)$；
6. $c$：无出边。

> 注意 $d$ 在 $b$ 之前被处理：拓扑序只要求「所有入边先处理完」，$d \to b$ 使 $d$ 必须早于 $b$；而 $a \to b$ 也早于 $b$。$a$ 与 $d$ 之间无约束，但 $a$ 是唯一入度为 0 的顶点，必须先处理。

### 逐步核对：Dijkstra 为什么是这个顺序

初始 $\delta(a) = 0$，其余 $\infty$。

| settle | $\delta$ | 松弛的边 | 松弛后的变化 |
|---|---|---|---|
| $a$ | 0 | $(a,b), (a,d)$ | $\delta(b) = 2$，$\delta(d) = 6$ |
| $b$ | 2 | $(b,c), (b,e), (b,f)$ | $\delta(c)=3$，$\delta(e)=5$，$\delta(f)=4$ |
| $c$ | 3 | 无 | — |
| $f$ | 4 | $(f,c)$ | $4+1=5 \gt 3$，不改进 |
| $e$ | 5 | $(e,f)$ | $5+2=7 \gt 4$，不改进 |
| $d$ | 6 | $(d,b), (d,e)$ | $6+1 \gt 2$，$6+0 \gt 5$，均不改进 |

> 关键差异：Dijkstra 在 $a$ 之后立刻处理 $\delta$ 最小的 $b$（$2$），而 DAG Relaxation 必须先处理 $d$（拓扑约束）。$c$ 的 $\delta=3$ 小于 $f$ 的 $4$，所以 $c$ 先 settle，但它没有出边，因此列表里看不到「从 $c$ 出发」的条目。

### Rubric（评分细则）

- 两个 relaxation order，各 5 分；
- shortest path distances 5 分；
- 每处错误（多加、漏掉、顺序颠倒）扣 1 分；
- 三个部分各自最低 0 分。

---

<!-- ===== p1-p2 ===== -->

## [problem] Problem 6-2. [10 points] Short Circuits（短路）

给定带权有向图 $G = (V, E, w)$ 与顶点 $s \in V$，并已知性质：对每个顶点 $v \in V$，**存在某条**从 $s$ 到 $v$ 的最小权路径至多经过 $k$ 条边。描述一个 algorithm，在 $O(|V| + k|E|)$ 时间内求出 $s$ 到每个 $v \in V$ 的 shortest-path weight。

> **[solution]** 分五步：先说明为什么标准 Bellman-Ford 不够、题目多给的条件怎么用；再把「一次建完分层图」改成「逐层增量建图」；然后给出正确性与终止条件；最后算时间。

### 第 1 步：问题的难点与突破口

图可能有 cycle、也可能有负权，乍看之下除了 Bellman-Ford 没有更好的办法——而 Bellman-Ford 是 $O(|V||E|)$。题目额外给了一个限制：**到每个顶点的某条最短路只经过很少的边**。

回忆 Bellman-Ford 的 duplicated graph（复制图）$G'$：第 $k'$ 层对应「至多 $k'$ 条边」的最短路。朴素的做是一次性建出 $|V|$ 层、再跑 DAG Relaxation。既然真正需要的最短路在 $k$ 层内就稳定，就可以**只增量地建到第 $k$ 层**，边建边松弛，一旦相邻两层距离不再变化就停。

### 第 2 步：增量构造

**初始化**：$G'$ 只含第 0 层（$v_0$，$v \in V$），距离初始化为

```math
\delta(s_0, v_0) = \infty \ \ (v \neq s), \qquad \delta(s_0, s_0) = 0
```

**归纳步**：设 $G'$ 已含第 $0$ 到第 $i$ 层，且 $\delta(s_0, v_j)$ 已对全部 $v \in V$、$j \in \{0, \ldots, i\}$ 算好。追加第 $i+1$ 层：加入顶点 $v_{i+1}$（$v \in V$），以及所有从第 $i$ 层指向第 $i+1$ 层的边 $(u_i, v_{i+1})$，权为 $w(u, v)$。

**为什么新层不影响旧层**：新层在拓扑序里排在旧层之后，$G'$ 中的边只从低层指向高层，所以不存在从新层回到旧层的边。因此已有的 $\delta(s_0, v_j)$（$j \le i$）保持不变。

**然后继续 DAG Relaxation**：只松弛第 $i$ 层顶点的出边，就正确算出 $\delta(s_0, v_{i+1})$ 对全部 $v$。

### 第 3 步：终止条件

题设保证：$s$ 到每个 $v$ 的最短路至多 $k$ 条边。因此对每个 $k' \ge k$，

```math
\delta(s, v) = \delta_{k'}(s, v) = \delta(s_0, v_{k'})
```

其中 $\delta_{k'}$ 表示「至多 $k'$ 条边」的最短距离。于是只要出现

```math
\delta(s_0, v_{k'}) = \delta(s_0, v_{k'+1}) \quad \text{for all } v \in V
```

就说明 $k' \ge k$，可以停止，输出 $\delta(s, v) = \delta(s_0, v_{k'})$。

> **† 原文省略的一步**：要让上述终止条件真的成立，第 $i+1$ 层的距离必须定义为「至多 $i+1$ 条边」，而不能是「恰好 $i+1$ 条边」。两种做法等价：
>
> 1. 在构造时把上一层值**继承**下来：$\delta(s_0, v_{i+1}) \leftarrow \delta(s_0, v_i)$，再用第 $i$ 层的出边松弛取 min；
> 2. 或者给每个 $v_i$ 加一条零权 **stay edge**（停留边）$(v_i, v_{i+1})$。
>
> 若严格按原文「只加层、只松弛新边」实现，得到的是「恰好 $i+1$ 条边」的距离。此时若 $s$ 到某 $v$ 的最短路只需 1 条边，那么对所有 $i \ge 1$ 都有 $\delta(s_0, v_i) = \infty$，两个相邻层永远「相等」（都是 $\infty$）或永远不相等，终止判据就失效。原文默认了继承语义但没写出来——这是描述缺口，不是数学错误，但实现时若漏掉会直接挂掉。

### 第 4 步：正确性

- **归纳不变式**：第 $i$ 层处理完后，$\delta(s_0, v_i)$ 等于「从 $s$ 到 $v$、至多 $i$ 条边」的最小权。
  - 基例 $i=0$：0 条边只能到 $s$ 自己，$\delta(s_0, s_0)=0$，其余 $\infty$，成立。
  - 归纳步：至多 $i+1$ 条边的最短路，要么至多 $i$ 条边（继承项），要么是「至多 $i$ 条边到某 $u$，再走 $(u,v)$」（松弛项）。两项取 min 恰好覆盖全部情况。
- **终止时**：$k' \ge k$，由题设 $\delta_{k'}(s, v) = \delta(s, v)$，输出正确。

### 第 5 步：运行时间

每个顶点从 $s$ 可达，故 $|V| = O(|E|)$。只构造到第 $k+1$ 层（找到两个相等的层就停），每层处理 $O(|E|)$ 条边，总计

```math
O(k|E|) = O(|V| + k|E|)
```

> 原文补充：题目最初给出 $|V|$ 这一项，是为了允许输入图**不连通**——此时先用一次 single-source reachability 把图限制到 $s$ 的可达部分，$|V|$ 就变成可达顶点数。对连通输入，这一项不再有独立意义。

### Rubric（评分细则）

- 正确算法描述，$O(k|E|)$：6 分；
- 正确性论证：2 分；
- 运行时间论证：2 分；
- 可给部分分；
- 正确但 $O(|V||E|)$ 的算法最多 4 分。

---

<!-- ===== p2-p3 ===== -->

## [problem] Problem 6-3. [20 points] Dynamite Detonation（炸药爆破）

超级间谍 Bames Jond 正在逃离恶霸 Silvertoe 的阿尔卑斯山巢穴。她偷了一副滑雪板和一张标出山中空地（clearing）与坡道（slope）的地图（共 $n$ 个），想从巢穴旁的空地 $L$ 滑到有雪地摩托接应的空地 $S$。

- 每块空地 $c_i \in C$ 有整数海拔 $e_i$。
- 每条坡道 $(c_i, c_j, \ell_{ij})$ 连接一对空地，是**单调**小径（海拔严格递减或严格递增），长度为正整数 $\ell_{ij}$。Bames 没时间上坡，所以她只走**降低海拔**的坡道。
- 上山途中，Bames 在已知位置 $C_D \subseteq C$ 埋了炸药。引爆会立刻把 $c_i \in C_D$ 的海拔从 $e_i$ 变成更低的值 $e'_i \lt e_i$。起爆器在空地 $D \in C$（此处无炸药）。若她到达 $D$，可以选择先引爆炸药再继续。

给定地图与炸药数据，描述一个 $O(n)$ 时间的 algorithm，求她必须滑行的**最小距离**（途中可以引爆炸药）。

> **[solution]** 核心是**两层状态**：引爆前与引爆后各建一张 DAG，用一条零权边把「引爆」这个动作接起来。

### 第 1 步：建两张 DAG

**$G_1$（引爆前）**：每块空地一个顶点；每条坡道按「指向较低海拔」定向成有向边（只保留严格降低海拔的坡道；不改变高度的坡道两个方向都不允许，直接删掉）。边权为坡道长度 $\ell_{ij}$。

因为每条边都严格降低海拔，$G_1$ 中沿边前进海拔单调下降，不可能回到原处，所以 $G_1$ 是 **DAG**。

**$G_2$（引爆后）**：用修改后的海拔 $e'_i$ 按**完全相同**的规则重建：每块空地一个顶点，每条坡道按 $e'$ 的高低定向，删掉不降海拔的，边权仍为 $\ell_{ij}$。

> 两张图的结构可能不同：引爆把某些空地压低后，原本「上坡」的坡道可能变成「下坡」，原本能走的也可能变成不能走。这正是必须重建、而不能在 $G_1$ 上直接改边的原因。

### 第 2 步：把「引爆」编码成一条边

把 $G_1$ 与 $G_2$ 拼成一张图 $G$：

- 加一条有向边 $D_1 \to D_2$，权为 $0$。走这条边 = 在空地 $D$ 引爆炸药。$D$ 处没有炸药，所以引爆不改变 $D$ 自己的海拔，两层的 $D$ 是同一物理位置。
- 加一个 **supernode（超节点）** $T$，从 $S_1$ 与 $S_2$ 各加一条零权边指向 $T$。

$S_1 \to T$ 表示「不引爆就到达 $S$」，$S_2 \to T$ 表示「引爆后到达 $S$」。

### 第 3 步：在 $G$ 上跑 DAG Relaxation

从 $L_1$（引爆前的起点）跑到 $T$。$G$ 仍是 DAG：$G_1$、$G_2$ 各自无环，唯一的跨层边是 $D_1 \to D_2$，方向从层 1 到层 2，回不去；$T$ 只有入边。所以 DAG Relaxation 可用。

**正确性（双向）**：

- 任取 Bames 的一条合法滑雪路线。若她没引爆，对应 $G_1$ 中 $L_1 \to S_1 \to T$ 的路径；若她在 $D$ 引爆，对应 $L_1 \to D_1 \to D_2 \to S_2 \to T$ 的路径（引爆前那段在 $G_1$，之后那段在 $G_2$）。路径权 = 总滑行距离。
- 反之，$G$ 中任意 $L_1 \to T$ 的路径，投影回山地就是一条合法路线：在 $G_1$ 段遵守原海拔的严格下降，经过 $D_1 \to D_2$ 后遵守新海拔的严格下降。

所以最短路径权 = 最小滑行距离。

### 第 4 步：规模与时间

每张图 $O(n)$ 个顶点、$O(n)$ 条边（坡道总数是 $n$ 的一部分，题目说「地图列出 $n$ 个空地/坡道」，即总规模 $O(n)$），加上 $O(1)$ 条额外边，$G$ 仍是 $O(n)$ 规模。DAG Relaxation 线性时间：

```math
O(|V_G| + |E_G|) = O(n)
```

### Rubric（评分细则）

- 构造出可解题的图：6 分；
- 正确算法描述：3 分；
- 正确性论证：2 分；
- 运行时间论证：3 分；
- 算法高效（$O(n)$）：6 分；
- 可给部分分。

---

<!-- ===== p3-p4 ===== -->

## [problem] Problem 6-4. [10 points] Conservative Cycles（保守力场）

在 Wenton 物理学中，力场要求粒子沿任意路径移动时做一定量的正功或负功。若沿**每个闭合回路**的总功为零，则称力场是 **conservative（保守的）**。给定由 $n$ 个位置 $\ell_i$ 与 $O(n)$ 个可能跃迁组成的离散力场，其中跃迁 $(\ell_i, \ell_j, w_{ij})$ 把粒子沿有向路径从 $\ell_i$ 移到 $\ell_j$，做功为整数 $w_{ij}$（可正可负）。描述一个 $O(n^2)$ 时间的 algorithm 判断力场是否 conservative。

> 脚注：$\ell_i$ 到 $\ell_j$ 有跃迁，**不蕴含** $\ell_j$ 到 $\ell_i$ 也有跃迁。

> **[solution]** 「所有闭合回路总功为零」等价于「不存在非零权 cycle」。把正、负两个方向各查一遍即可。

### 第 1 步：建图

对每个位置 $\ell_i$ 建顶点，对每个跃迁 $(\ell_i, \ell_j, w_{ij})$ 建有向边 $(\ell_i, \ell_j)$，权 $w_{ij}$。

**目标**：判断 $G$ 中是否存在**权不为零**的 cycle。

- 若存在**负权** cycle → 不 conservative；
- 若存在**正权** cycle → 把所有边权取负，它就变成负权 cycle → 也不 conservative；
- 若所有 cycle 权都为 0 → conservative。

### 第 2 步：加超节点，让 Bellman-Ford 能查全图

加 supernode $s$，对每个 $v \in V$ 加零权有向边 $(s, v)$。

> 这一步是必须的：Bellman-Ford 只能从单一源点检测**该源点可达**的负环。加 $s$ 后所有顶点都可达，且 $s$ 没有入边、回不到 $s$，所以**不新增任何 cycle**——检测结果与 $G$ 完全一致。

### 第 3 步：两次 Bellman-Ford

1. 从 $s$ 跑 Bellman-Ford，检测负权 cycle；
2. 把所有边权取负（$w \leftarrow -w$），再从 $s$ 跑一次 Bellman-Ford，检测负权 cycle——这对应原图中的**正权** cycle。

若任一次检测到负权 cycle，返回「力场不 conservative」；否则返回「conservative」。

**为什么覆盖完整**：任何非零权 cycle 的权要么为负、要么为正（整数，非零）。负的被第 1 次抓到，正的被第 2 次抓到。零权 cycle 不影响判定，允许存在。

### 第 4 步：复杂度

原图 $n$ 个顶点、$O(n)$ 条边；加超节点后

```math
|V'| = n + 1, \qquad |E'| = O(n) + n = O(n)
```

Bellman-Ford 是 $O(|V'||E'|)$：

```math
O(n \cdot n) = O(n^2)
```

两次只差常数因子 2。

### 原文附注：更快的 $O(n)$ 做法（超出本课范围）

- 用改造过的 DFS 在 $O(n)$ 时间内求出 $G$ 的 **SCC（strongly connected components，强连通分量）**；
- 在每个 SCC 内用 DFS 给每个顶点赋 shortest-path length potential（最短路长度势）；
- 再用这些势在 $O(n)$ 时间内检查每个 SCC 的每条边。

> 逻辑与 Problem 6 的 Johnson 重赋权同源：若对所有边 $(u,v)$ 都有 $w(u,v) = \phi(v) - \phi(u)$，则沿任何闭合回路求和 telescope 成 0。SCC 把「可能成环」的部分切出来，逐块验证。

### Rubric（评分细则）

- 正确算法描述：3 分；
- 正确性论证：2 分；
- 运行时间论证：2 分；
- 算法高效（$O(n^2)$）：3 分；
- 可给部分分。

---

<!-- ===== p4-p5 ===== -->

## [problem] Problem 6-5. [20 points] SparkPlug Derby（火花塞德比）

赛车 LightQueen McNing 想开去加州参加年度公路赛 SparkPlug Derby。她的地图包含：

- 全国 $n$ 个路口 $x_i$，每个标有正整数海拔 $e_i$，以及**是否有加油站**；
- $r$ 条道路连接路口，每条路 $r_j$ 标有正整数 $t_j$，表示沿它行驶（任一方向）所需时间。

有些路口连接很多道路，但**任一路口的平均道路数小于 5**。LightQueen 要从 Carburetor Falls（路口 $s$）到 SparkPlug Derby 赛道（路口 $t$），约束如下：

- 油箱容量为正整数 $g \lt n$：最多装 $g$ 单位油（出发时**满油**）。途中可在任何有加油站的路口**按任意整数单位**加油；加 1 单位油恰需 $t_G$ 时间。
- 只有**上坡**才耗油：从海拔 $e_i$ 的路口 $x_i$ 开到海拔 $e_j$ 的 $x_j$，若 $e_j \gt e_i$ 则耗 $e_j - e_i$ 单位油，否则耗 0。

给定地图，描述一个 $O(n^2 \log n)$ 时间的 algorithm，返回**全程油量严格为正**的最快路线（若存在）。

> **[solution]** 状态 = （路口，当前油量）。把油量做成顶点副本，三种动作做成三类边。

### 第 1 步：状态图 $G$

**顶点**：对每个路口 $v$，对每个 $i \in \{1, \ldots, g\}$ 建顶点 $v_i$，语义是「在路口 $v$、油箱里有 $i$ 单位油」。

**边**：对每条双向道路 $\{u, v\}$（行驶时间 $t(u, v)$），设两端海拔为 $e(u), e(v)$，不妨设 $e(u) \le e(v)$。建三类**有向**边：

**1. 下坡边（Down-hill Road Edges）**

从高处的 $v$ 到低处的 $u$ 不耗油，所以对每个 $i \in \{1, \ldots, g\}$ 加

```math
(v_i,\ u_i) \quad \text{weight } t(u, v)
```

**2. 上坡边（Up-hill Road Edges）**

- 若 $e(u) = e(v)$（平路），再补反方向，对每个 $i \in \{1, \ldots, g\}$ 加

```math
(u_i,\ v_i) \quad \text{weight } t(u, v)
```

- 若 $e(v) - e(u) = \ell \gt 0$，上坡耗 $\ell$ 单位油。为了**绝不低于 0**，只允许油量至少 $\ell + 1$ 的状态出发，于是对每个 $i \in \{\ell + 1, \ldots, g\}$ 加

```math
(u_i,\ v_{i - \ell}) \quad \text{weight } t(u, v)
```

> 这一步同时实现了两个约束：**油耗** $i \mapsto i - \ell$，以及**油量严格为正**（$i - \ell \ge 1$）。若写成 $i \ge \ell$，就会允许到达时油量为 0，违反题意。

**3. 加油站边（Gas Station Edges）**

在每个有加油站的路口 $v$，加

```math
(v_i,\ v_{i+1}) \quad \text{weight } t_G, \quad i \in \{1, \ldots, g-1\}
```

每加 1 单位油花 $t_G$，且不能超过容量 $g$（所以 $i$ 只到 $g-1$）。

### 第 2 步：规模记账

- 下坡边：$gr$ 条；
- 上坡边：至多 $gr$ 条；
- 加油站边：至多 $(g-1)n$ 条。

所以

```math
|V_G| = gn, \qquad |E_G| = O\bigl(g(r + n)\bigr)
```

题目说「平均每个路口的道路数小于 5」，每条路连两个路口，故 $2r \lt 5n$，即 $r = O(n)$。又 $g \lt n$。于是

```math
|V_G| = O(n^2), \qquad |E_G| = O(n^2)
```

### 第 3 步：求最短路

从 $s_g$（出发满油）跑 SSSP，取到任意 $t_i$（$i \in \{1,\ldots,g\}$）的最小值，再沿 parent pointers 回推路线；若都不可达，返回不存在。

**为什么正确**：$G$ 中任一路径都对应一条合法行车路线——每走一条下坡边油量不变、每走上坡边按海拔差扣油且保证扣完仍为正、每走一条加油站边加 1 单位油并花 $t_G$；路径权就是总时间。反过来，任何合法路线都能按「路口 + 油量」的轨迹逐段映射成 $G$ 中的路径。所以最短路径 ↔ 最快合法路线。

$G$ 可能有 cycle，但所有边权为正（$t, t_G$ 都是正整数），用 **Dijkstra**：

```math
O\bigl(|E_G| + |V_G| \log |V_G|\bigr)
=
O\bigl(n^2 \log(n^2)\bigr)
=
O(n^2 \log n)
```

构造图花 $O(n^2)$，取 $\min_i$ 花 $O(n)$，总计仍是 $O(n^2 \log n)$。

### Rubric（评分细则）

- 构造出可解题的图：6 分；
- 正确算法描述：3 分；
- 正确性论证：2 分；
- 运行时间论证：3 分；
- 算法高效（$O(n^2 \log n)$）：6 分；
- 可给部分分。

---

<!-- ===== p7 ===== -->

## [problem] Problem 6-6. [25 points] Johnson's Algorithm（Johnson 算法）

本题要求实现 **Johnson's Algorithm**，在一般带权有向图 $G$ 上计算 all-pairs shortest-path weights（全源最短路径权），如 Lecture 14 所述。

输入：正整数 $n$，顶点编号 $0$ 到 $n-1$；以及三元组元组 $S$，每个 $(u, v, w)$ 表示一条从 $u$ 到 $v$、权为 $w$ 的有向边。

输出：长度为 $n$ 的 tuple $D$，其中 $D[u][v] = \delta(u, v)$；若输入图含 negative-weight cycle（负权环），返回 `None`。

请实现模板中的 `johnson(n, S)`。模板已含可用的 Bellman-Ford 与 Dijkstra（用 binary heap 作 priority queue），改编自 recitation notes。注意：若要复用这些实现，你需要自己构造 adjacency list 与 weight function。代码模板与测试用例可从课程网站下载。

> **[solution]**

> **† 排版说明**：PDF 文本层里这段代码每行前粘着行号（`1`、`3`、`4`…），且缩进已丢失（`for (u, v, w) in S:` 的下一行 `Adj[u].append(v)` 在提取结果里与 `for` 齐头）。下面的缩进是**按语义重建**的，语句内容、变量名与注释文字未改。三处关键缩进：`wf` 的两个 `def` 必须与外层 `def johnson` 的缩进层级区分（否则第二个 `wf` 不会遮蔽第一个）；第 19 行 `for u in range(n):` 与第 18 行 `def wf` 同级；第 21–23 行的 `for v` 在 `for u` 内、`D[u][v]` 在 `if d[v] < INF` 内。

```python
INF = 99999      # 距离的量级不会超过这个数

def johnson(n, S):
    D = [[INF for _ in range(n)] for _ in range(n)]
    Adj = [[] for _ in range(n)]      # 构造图
    W = {}
    for (u, v, w) in S:
        Adj[u].append(v)
        W[(u, v)] = w
    Adj.append([i for i in range(n)]) # 从超节点跑 Bellman-Ford
    for i in range(n):
        W[(n, i)] = 0
    def wf(u, v): return W[(u, v)]
    args = bellman_ford(Adj, wf, n)
    if args is None:
        return None
    h, _ = args
    def wf(u, v): return W[(u, v)] + h[u] - h[v]
    for u in range(n):               # 在重赋权图上算 SSSP
        d, parent = dijkstra(Adj, wf, u)
        for v in range(n):
            if d[v] < INF:
                D[u][v] = d[v] - h[u] + h[v]
    return tuple(tuple(row) for row in D)
```

### 逐步解读

**第 1 步：加超节点**（第 10–12 行）。`Adj.append([i for i in range(n)])` 在邻接表末尾追加一个顶点（编号恰为 `n`，因为原顶点是 `0..n-1`），它到所有 $i$ 有零权边。`W[(n, i)] = 0` 写入这些边的权。

> 这与 Quiz 2 Problem 5、PS6 Problem 6-4 的做法完全一样：**超节点让所有顶点可达**，从而一次 Bellman-Ford 就能拿到全图的 shortest-path distance 或检测出负环。

**第 2 步：Bellman-Ford 求 potential**（第 13–17 行）。`wf` 先返回原始权；`bellman_ford(Adj, wf, n)` 从超节点 `n` 出发。若返回 `None`，说明存在负权环，直接返回 `None`。否则 `h, _ = args` 取出 distance 数组 $h$，它就是 **potential（势函数）**。

**第 3 步：重赋权**（第 18 行）。把 `wf` **重新定义**为

```math
w'(u, v) = w(u, v) + h[u] - h[v]
```

Python 的函数名重绑定后，下面 `dijkstra(Adj, wf, u)` 用的是新版本。因为 $h$ 是最短距离，三角不等式 $h[v] \le h[u] + w(u,v)$ 保证 $w'(u,v) \ge 0$——Dijkstra 可用。

**第 4 步：每个源点跑 Dijkstra，再还原**（第 19–23 行）。`d[v]` 是重赋权图上的距离：

```math
d'(u, v) = \delta(u, v) + h[u] - h[v]
```

反解得

```math
\delta(u, v) = d'(u, v) - h[u] + h[v]
```

正是第 23 行的 `d[v] - h[u] + h[v]`。

**第 5 步：不可达保持 `INF`**。`if d[v] < INF` 只为真实可达的对赋值；不可达的对保留初始的 `INF`。

### 复杂度

- Bellman-Ford：$O(n \cdot (|E| + n))$；
- Dijkstra 跑 $n$ 次：$O(n(|E| + n) \log n)$，稠密图下为 $O(n^3 \log n)$ 级别；
- 这与 Johnson 算法的标准界一致（稀疏图为 $O(|V||E| + |V|^2 \log |V|)$）。

> 注意代码里 `Adj` 在加超节点后**没有删掉**，Dijkstra 也在含超节点的图上跑。这不会破坏结果：原图中没有任何边指向超节点 `n`（`S` 里的顶点编号只到 `n-1`），所以从 $u \lt n$ 出发根本走不到超节点；它只是多了一个孤立出边源，不影响 $0..n-1$ 之间的距离。

---

<!-- ===== p8 ===== -->

## [section] 版权页

MIT OpenCourseWare，<https://ocw.mit.edu>。6.006 *Introduction to Algorithms*，Spring 2020。

---

## [note] 这一份习题在训练什么

**其一：把「非标准约束」翻译成「标准图问题」的四种语法。** 6-1 是纯执行练习，目的是让 relaxation order 这件事变成肌肉记忆——DAG Relaxation 的顺序由 topological order 决定，Dijkstra 的顺序由 $\delta$ 的大小决定，两者不同源。6-2 用「层」编码边数，6-3 用「层」编码状态（引爆前/后），6-4 用「取负」把正环检测归约成负环检测，6-5 用「顶点副本」编码油量。四条路都指向同一件事：**图算法的能力边界由建模决定，而不是由算法本身决定**。

**其二：负权是这份习题的暗线。** 6-2 处理有负权但最短路短的图；6-4 用两次 Bellman-Ford 分别抓负环与正环；6-5 因为油量状态转移而天然非负、可用 Dijkstra；6-6 用 Johnson 的势函数把负权图变成非负图。四道题合起来正好是「负权的四种处置方式」：分层绕开、双向检测、状态转移消去、势函数平移。

**其三：复杂度里的 $O(n)$ 与 $O(n^2)$ 都必须能被「规模记账」验证。** 6-3 的 $O(n)$ 来自两张 DAG 各 $O(n)$；6-4 的 $O(n^2)$ 来自一次 Bellman-Ford 在 $O(n)$ 边上的 $O(n)$ 轮；6-5 的 $O(n^2 \log n)$ 来自 $g \lt n$、$r = O(n)$ 两条题设。把这两条题设拿掉，6-5 立刻退化——**题设不是装饰，是复杂度界的前提**，这一点在评分细则里表现为「算法高效」单独占 6 分。
