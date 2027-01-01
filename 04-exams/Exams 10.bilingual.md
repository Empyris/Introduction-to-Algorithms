# 6.006 Solution: Quiz 2（第二次小测·解答）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 90 分钟，满分 90 分。不要在任何一题上停留太久。先浏览全部题目，再按最能推进的顺序动手。
- 允许携带两张双面 letter-sized 的手写笔记。不允许 calculators、cell phones 及其他 programmable 或 communication devices。
- 把解答写在预留空白处。答题页会被扫描、按题拆分后分别评分。空白不够时写「Continued on S1」（或 S2、S3），并在末尾对应的 scratch page 上续写。
- 不要把时间与纸张浪费在重新推导 lecture、recitation 或 problem sets 里学过的事实上，直接引用即可。
- 写 algorithm 时，清楚的英文描述就够，不要求 pseudo-code。但必须论证 correctness，并分析 asymptotic running time。即使没达到要求的 bound，correct 的低效解也有 partial credit。
- 仔细看每题的 instructions。视题目而定，不完整的答案也可能得 partial credit。

## 分值表（Points）

| Problem | Parts | Points |
|---|---|---|
| 1: Information | 2 | 2 |
| 2: Exact Edges | 1 | 16 |
| 3: Color Cost | 1 | 18 |
| 4: Orkscapade | 1 | 18 |
| 5: Count Cycles | 1 | 18 |
| 6: Bellham's Fjord | 1 | 18 |
| Total | | 90 |

`Name:` ＿＿＿＿＿＿＿＿＿＿＿＿　　`School Email:` ＿＿＿＿＿＿＿＿＿＿＿＿

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

> **Solution：** OK！

**（b）[1 point]** 在每一页顶端写下你的名字。

> **Solution：** OK！

---

## Problem 2. [16 points] Exact Edges（恰好 k 条边）

给定 weighted, directed graph $G = (V,E,w)$，边权可正可负；再给定某个顶点 $v \in V$。描述一个 $O(k|E|)$ 时间 algorithm，返回**包含顶点 $v$ 且恰好有 $k$ 条边**的任意 cycle 的最小 weight；若不存在则返回不存在。请回想：cycle 可以重复顶点与边。

> **Solution：** 先假设 $G$ 中所有顶点都从 $v$ 可达，于是 $|V| = O(|E|)$；否则先用 BFS 或 DFS 从 $v$ 求 single source reachability（单源可达性），并在 $O(|E|)$ 时间内把 $G$ 换成「从 $v$ 可达的子图」。构造新图 $G' = (V', E')$：
>
> - 对每个 $v \in V$ 建 $k+1$ 个 vertices：$v_i$，$i \in \{0,\ldots,k\}$；
> - 对每条边 $(u,v) \in E$ 建 $k$ 条 edges：$(u_{i-1}, v_i)$，$i \in \{1,\ldots,k\}$。
>
> $G'$ 有 $(k+1)|V| = O(k|E|)$ 个 vertices、$k|E|$ 条 edges，共 $k+1$ 层。它有一条关键性质：$G'$ 中从 $v_0$ 到 $v_k$ 的 path，与 $G$ 中过 $v$、恰好含 $k$ 条边、weight 相同的 cycle 一一对应——因为层号每增加一层恰好多走一条边。于是从 $v_0$ 在 $G'$ 中解 SSSP，返回 $v_k$ 的最小 weight path。由于 $G'$ 的边总是让下标增加，$G'$ 是 DAG，故可用 DAG relaxation 在 $G'$ 规模的线性时间内解 SSSP。加上最初的剪枝，该 algorithm 总时间 $O(k|E|)$。
>
> **常见错误：**
> - 在有向图上用 BFS 检测 cycle（要用 DFS）；
> - 试图枚举所有长度为 $k$ 的 paths 或 cycles（可能指数级）；
> - 用 Bellman-Ford 却没去掉「停在原地」的零权边（可能用到少于 $k$ 条边）；
> - 找的是含 $k-1$ 条边的 cycle 而不是 $k$ 条；
> - 去找 negative-weight cycle（题目问错了）；
> - 没有先跑可达性 algorithm 把图剪到从 $v$ 可达的部分。

---

## Problem 3. [18 points] Color Cost（颜色代价）

图的 3-color labeling 把每条边映射到 red、green 或 blue 之一。3-color labeled path 的 color cost 定义为：path weight，加上每**改变一次颜色**就计入的正整数 $w_c$。

例如下图（四个顶点 $\{a,b,c,d\}$，weight 为 $w_1$ 的 blue 边 $(a,b)$、weight 为 $w_2$ 的 red 边 $(b,c)$、weight 为 $w_3$ 的 blue 边 $(c,d)$）中，path $(a,b,c,d)$ 的 color cost 为 $w_1 + w_2 + w_3 + 2w_c$，因为改变了两次颜色。

```
a --w1(blue)-- b --w2(red)-- c --w3(blue)-- d
```

[Figure 1：原文为四顶点链 $a \to b \to c \to d$，三段边颜色依次 blue、red、blue，weight 为 $w_1,w_2,w_3$；上图为文字化重建。]

给定只含正边权的 connected, weighted, undirected graph $G = (V,E,w)$ 的 3-color labeling $c : E \to \{r,g,b\}$，以及两个顶点 $s,t \in V$，描述一个 efficient algorithm 返回从 $s$ 到 $t$、color cost 最小的 path。

> **Solution：** 构造新图 $G' = (V', E')$：
>
> - 对每个 $v \in V$ 建 3 个 vertices：$v_i$，$i \in \{r,g,b\}$，表示「经一条颜色为 $i$ 的边到达顶点 $v$」；
> - （vertex-edges）对每个 $v \in V$ 建 3 条 undirected edges：$\{v_r, v_b\}$、$\{v_g, v_r\}$、$\{v_b, v_g\}$，weight 均为 $w_c$；
> - （edge-edges）对每条 undirected edge $\{u,v\} \in E$（weight $w$、颜色 $c(u,v)$）建 1 条 undirected edge：$\{u_{c(u,v)}, v_{c(u,v)}\}$，weight 为 $w$。
>
> $G'$ 有 $3|V|$ 个 vertices 与 $3|V| + |E|$ 条 edges。它的关键性质是：$G'$ 中从任一 $s_i$ 到任一 $t_j$（$i,j \in \{r,g,b\}$）的任意 path 的最小 weight，等于 $G$ 中从 $s$ 到 $t$ 的任意 3-color labeled path 的最小 color cost——因为在某个顶点切换颜色就必须走一条 weight 为 $w_c$ 的 edge。于是解三次 SSSP，分别从每个 $s_i$ 出发，取到任一 $t_j$ 的最小 weight，并按课上讲的方式用 parent pointers 还原出最小 path 返回。由于该图只有正 edge weights，可用 Dijkstra 在 $O(|V| + |E| + |V|\log|V|) = O(|E| + |V|\log|V|)$ 时间内解 SSSP。
>
> 注：可以用一个 supernode 避免跑三次 Dijkstra，但那只是省一个常数因子。也可以不加 vertex-edges，改为对每条 edge 加三条方向、权重都调好的 edge，但这些 edge 必须指向「颜色与对应 edge 同色」的那个 vertex。
>
> **常见错误：**
> - 错误地试图改 Dijkstra 以携带状态；
> - 没找到（或找错了）跑 SSSP 的 source；
> - 在 duplicated graph 中把 edge 的 weight 或方向弄错。

---

## Problem 4. [18 points] Orkscapade（兽人历险）

Ranger Raargorn 需要把一封信从家乡 Tina's Mirth 送到 Riverdell，但 Midgard 的城镇已被一支 $k$ 个 Orks 的军队占领。她有一张地图：$n$ 个城镇与 $3n$ 条道路，每条道路双向连接一对城镇。Scouts 已查明每个城镇 $i$ 驻扎的 Orks 数 $r_i \ge 1$。描述一个 $O(k)$ 时间 algorithm，找出一条从 Tina's Mirth 到 Riverdell 的 path，使沿途城镇中遇到的总 Orks 数最少。更慢但 correct 的 algorithm 也能得 partial credit，例如 $O(k\log k)$ 或 $O(nk)$。

> **Solution：** 构造图 $G = (V,E)$：
>
> - 对每个城镇 $v$，建一条由 $r_v$ 个 vertices 组成的链 $(v_1,\ldots,v_{r_v})$，用 $r_v - 1$ 条无向边连接，即对所有 $i \in \{1,\ldots,r_v-1\}$ 建 unweighted directed edge $(v_i, v_{i+1})$；
> - 对城镇 $u$ 与 $v$ 之间的每条道路，建两条 unweighted directed edges：$(u_{r_u}, v_1)$ 与 $(v_{r_v}, u_1)$。
>
> $G$ 有 $\sum_v r_v = k$ 个 vertices 与 $2(3n) + \sum_v (r_v - 1) = 5n + k$ 条 edges。由于每个城镇至少有 1 个 Ork，$k \ge n$，故 $G$ 规模为 $O(k)$。令 $s$、$t$ 分别对应 Tina's Mirth 与 Riverdell。$G$ 有关键性质：从 $s_1$ 到 $t_{r_t}$ 的任何 path 都对应一条从 Tina's Mirth 到 Riverdell、穿越边数等于沿途城镇所遇 Orks 数的 path——因为对连接城镇 $u$ 与 $v$ 的任一条道路，从 $u_1$ 走到 $v_1$ 必须在 $G$ 中穿越 $r_v$ 条边。于是从 $s_1$ 到 $t_{r_t}$ 用 BFS 解 unweighted SSSP，$O(k)$ 时间，再沿 parent pointers 返回找到的最短路所经过的城镇序列。
>
> **常见错误：**
> - 没有按 vertex weight 给边定向，或没有把图定义清楚；
> - 把所有边都展开，导致 $O(nk)$ 的展开（例如一个有 $\Theta(k)$ 个 Orks 的城镇可能连到 $\Theta(n)$ 条道路）；
> - 用未经修改的 Dijkstra 想达到 $O(k\log k)$；
> - 顶点权重展开错误（path 长度应为 $r_i - 1$ 而不是 $r_i$）；
> - 在 BFS 或 DFS tree 上找最短路（那上面可能不含最短路）。

---

## Problem 5. [18 points] Count Cycles（数环）

若对每个顶点 $v \in V$，$G$ 中从 $v$ 可达的 simple negative-weight cycle 至多一个，则称 weighted directed simple graph $G = (V,E,w)$ 是 cycle-sparse 的。给定 cycle-sparse graph，描述一个 $O(|V|^3)$ 时间 algorithm 返回 $G$ 中 negative-weight cycles 的**个数**。

> 1 回想：若一个 cycle 访问任一顶点至多一次，则称它是 simple 的。

> **Solution：** 构造新图 $G'$：在 $G$ 上加一个 supernode $x$，并对每个 $v \in V$ 加一条 zero-weight directed edge $(x,v)$。然后从 $x$ 在 $G'$ 中用 Bellman-Ford 解 SSSP，给每个 $v \in V$ 标上最短路径距离 $\delta(x,v)$。对每个 $v \in V$，$\delta(x,v) = -\infty$ 当且仅当 $v$ 可从 $G$ 中某个 negative-weight cycle 到达（因为加 $x$ 既不新增也不删除任何 cycle）。
>
> 进一步，对任一条 directed edge $(u,v)$，若 $\delta(x,u) = \delta(x,v) = -\infty$，则 $u$ 与 $v$ 都能从**同一个** simple negative-weight cycle 到达（因为 $v$ 可从 $u$ 到达，而每个顶点至多可从一条 simple negative-weight cycle 到达）。
>
> 于是，只在满足 $\delta(x,v) = -\infty$ 的 vertices $v \in V$ 上构造新图 $G''$：若 $u$ 与 $v$ 在 $G$ 中共享一条 directed edge，则在 $G''$ 中连一条 undirected edge。$G''$ 有关键性质：$G''$ 的 connected components 个数等于 $G$ 中 negative-weight cycles 的个数。故用 Full-BFS 或 Full-DFS 统计并返回 $G''$ 的 connected components 个数。该 algorithm 花 $O(|V|+|E|)$ 构造 $G'$、$O(|V||E|)$ 跑 Bellman-Ford、$O(|V|+|E|)$ 构造 $G''$、再 $O(|V|+|E|)$ 统计 $G''$ 的 connected components，总 running time $O(|V||E|) = O(|V|^3)$。
>
> **常见错误：**
> - 描述 algorithm 时普遍不够精确；
> - 试图枚举所有 paths 或 cycles（可能指数级）；
> - 反复跑 Bellman-Ford，一般得到 $|V| \cdot O(|V||E|) = O(|V|^4)$ 时间；
> - 声称 $|E| = O(|V|)$（简单图其实是 $O(|V|^2)$，正是它让 $|V||E| = O(|V|^3)$）；
> - 把 connected components 与 strongly connected components 混淆。

---

## Problem 6. [18 points] Bellham's Fjord（Bellham 的峡湾）

Gralexandra Bellham 想开电动车在挪威从 Oslo 的某地 $s$ 前往某处风景优美的 Fjord 所在地 $t$。她有挪威 $n$ 个地点的地图，以及直接连接这些地点的 $O(n)$ 条 one-way roads。

- 每个地点 $x$ 标有它高于海平面的（正或负）整数 height $h(x)$。
- 她的车有 regenerative braking，下坡时可发电。每条从 $x$ 到 $y$ 的道路标有整数 energy $J(x,y)$：沿该路行驶时，车会消耗（正值）或产生（负值）这部分能量。
- 由物理定律，$J(x,y)$ 总是严格大于地点 $x$ 与 $y$ 之间的 potential energy 差，即
  ```math
  J(x,y) > m \cdot g \cdot (h(y) - h(x))
  ```
  其中 $m$ 是车质量，$g$ 是重力加速度。

她的电池容量极大：$b > 2nk$，其中 $k$ 是任意道路的 $|J(x,y)|$ 的最大值。假设她从 $s$ 出发时是半容量，即 $\lfloor b/2 \rfloor$，描述一个 $O(n\log n)$ 时间 algorithm 判定 Bellham 到达 $t$ 时电池中最多能有多少能量。更慢但 correct 的 algorithm 也能得 partial credit，例如 $O(n^2)$。

> **Solution：** 构造图 $G$：为挪威 $n$ 个地点各建一个 vertex，为 $O(n)$ 条道路各建一条 directed edge——具体地，对每条从 $u$ 到 $v$ 的道路，加一条 weight 为 $J(u,v)$ 的 directed edge $(u,v)$。于是「$\lfloor b/2 \rfloor$ 减去 $G$ 中从 $s$ 到 $t$ 的最小 weight path 的 weight」，就对应 Bellham 到达 $t$ 时可能拥有的最大能量——前提是途中既不超出也不耗尽电池。
>
> 先证明 $G$ 中每条从 $s$ 到 $t$ 的最小 weight path 都是 simple 的。只需证明 $G$ 中每个 directed cycle 的 weight 都为正。考虑 cycle $(c_0,\ldots,c_{k-1},c_k = c_0)$，其 weight 为
>
> ```math
> \sum_{i=1}^{k} J(c_{i-1}, c_i) > \sum_{i=1}^{k} m g\,(h(c_i) - h(c_{i-1})) = 0
> ```
>
> 正是所求。$G$ 中任何 simple path 至多走 $n - 1$ 条边，故其 weight 的绝对值至多 $(n-1)k < b/2$。于是 $\lfloor b/2 \rfloor$ 减去 $G$ 中任何 simple path 的 weight，结果总是 $> 0$ 且 $< b$（所以 Bellham 沿 simple path 从 $s$ 开到 $t$ 既不会耗尽也不会超出电池）。
>
> 最后，通过解 SSSP 求从 $s$ 到 $t$ 的最小 weight path 的 weight。不幸的是 Bellman-Ford 需要 $O(n^2)$ 时间，太慢。不过我们可以利用题目给的 vertex potentials（顶点势），像 Johnson's algorithm 那样对 $G$ 的边做 re-weighting，使权重全为正，同时保持最短路不变。具体地，造新图 $G'$，与 $G$ 完全相同，只把每条边 $(u,v)$ 的 weight 改成
>
> ```math
> J(u,v) - m g\,(h(v) - h(u)) > 0
> ```
>
> 这个变换保持最短路，因为从（例如）$a$ 到 $b$ 的每条 path 的 weight 都改变同一个量 $m g\,(h(b) - h(a))$。于是从 $s$ 在 $G'$ 中跑 Dijkstra，求出到 $t$ 的任意 path 的最小 weight $D$，返回 $\lfloor b/2 \rfloor - (D - m g\,(h(t) - h(s)))$。
>
> 构造 $G$ 用 $O(n)$，re-weighting 成 $G'$ 也用 $O(n)$，随后从 $s$ 在 $G'$ 中跑 Dijkstra 用 $O(n\log n)$，故总时间 $O(n\log n)$。
>
> **常见错误（for Problem 6）：**
> - 直接用 Bellman-Ford，得到 $O(n^2)$ 的 algorithm（只能拿一半分）；
> - 用 Bellman-Ford 去求新权重，仍然是 $O(n^2)$；
> - 权重用了 $-J$ 而不是 $J$；
> - 把图按 $b$ 倍复制（低效，$b$ 可能远大于 $n$）。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 3，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸续写，但务必在题目所在页写上「Continued on S1」（对应 S2、S3）。原文附 3 张同样格式的草稿页；Problem 6 的常见错误汇总在 S1 页，已并入上文对应小节，此处保留版面结构。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
