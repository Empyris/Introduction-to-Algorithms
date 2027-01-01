# Quiz 2 Review（第二次小测复习·含解答）

> Introduction to Algorithms: 6.006，Massachusetts Institute of Technology
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## Scope（范围）

- Quiz 1 的内容仍在 fair game（可考范围）内，但不重点强调。
- 6 讲 graph 相关 lecture：L09–L14；2 个 Problem Sets：PS5–PS6。

---

## Graph Problems（图论问题清单）

- Graph reachability：用 BFS 或 DFS，$O(|E|)$ 时间。
- Graph exploration / connected components：用 Full-BFS 或 Full-DFS。
- Topological sort / Cycle detection：用 DFS。
- Negative-weight cycle detection：用 Bellman-Ford。
- Single Source Shortest Paths（SSSP）：

| Graph | Weights | Name | SSSP Algorithm Running Time $O(\cdot)$ |
|---|---|---|---|
| DAG | Any | DAG Relaxation | $\lvert V \rvert + \lvert E \rvert$ |
| General | Unweighted | BFS | $\lvert V \rvert + \lvert E \rvert$ |
| General | Non-negative | Dijkstra | $\lvert V \rvert\log\lvert V \rvert + \lvert E \rvert$ |
| General | Any | Bellman-Ford | $\lvert V \rvert \cdot \lvert E \rvert$ |

> 原表列头在文字层中被排成三行错位，上表按语义还原（†）。

- All Pairs Shortest Paths（APSP）：
  - 把某个 SSSP algorithm 跑 $|V|$ 次；
  - Johnson's algorithm 可在 $O(|V|^2\log|V| + |V||E|)$ 时间内解决带负权的 APSP。

---

## Graph Problem Strategies（图论题解题策略）

- 一定要用题目的 parameters 显式地描述你构造的图。
- 把问题转化为「求最短路 / 找环 / 拓扑排序 / 连通分量」等。
- 复制顶点常常有用——把额外信息编码进顶点。
- 增加 auxiliary vertices / edges 常常有用。
- 预处理图常常有用（例如删掉图的一部分）。

---

## Graph Problem Common Mistakes（图论题常见错误）

- **定义你的图！** 清楚写出 vertices、edges、weights，并把数量数清楚！
  - 例如：构造图 $G = (V,E)$，对每个……建一个 vertex，对每个……建一条 weight 为 $w$ 的有向边 $(u,v)$。
- 说明你**在解什么问题**，而不只是用了什么 algorithm。
  - 例如：从 $s$ 出发跑 DAG Relaxation 求 SSSP……
- 把你解的 graph problem **接回**原问题。
  - 例如：$G$ 中从 $s$ 到 $t$ 的 path 的 weight 对应某条驾车路线沿途的 tolls 之和，所以最小 weight 的 path 对应使 tolls 最小的路线。

---

## Problem 1. Counting Blobs（S18 Quiz 2，数色块）

图像是由黑白方形 pixels 组成的 2D grid，每个白色 pixel 都属于某个 blob。若两个白色 pixel 共享 grid 的一条边，则属于同一 blob。黑色 pixels 不属于任何 blob。给定表示图像的 $n \times m$ array，描述一个 $O(nm)$ 时间 algorithm 统计 blobs 个数。

> **Solution：** 构造图 $G$：每个白色 pixel 建一个 vertex；若两个 vertex 对应的 pixel 都是白色且共享 grid 的一条边，则它们之间连一条 undirected edge。该图至多 $O(nm)$ 个 vertices、至多 $O(nm)$ 条 edges（因为每个 pixel 至多与四个其他 pixels 共享边），故可在 $O(nm)$ 时间构造。$G$ 的每个 connected component 对应一个 blob，所以跑 Full-BFS 或 Full-DFS 在 $O(nm)$ 时间统计 $G$ 的 connected components 个数。

---

## Problem 2. Unicycles（S18 Quiz 2，单环图）

给定 connected undirected graph $G = (V,E)$，weights 严格为正 $w : E \to \mathbb{Z}^{+}$，且 $|E| = |V|$，描述一个 $O(|V|)$ 时间 algorithm 求从 $s$ 到 $t$ 的最小 weight path。

> **Solution：** 在只含正权边的 weighted tree 中，任意两顶点之间有唯一的 simple path，它也就是最小 weight path。从任一源顶点 $s$ 在树上做 depth-first search，可在 $O(|V|)$ 时间内得到一棵 directed DFS tree（因为 $|E| = |V| - 1$）。然后按 directed DFS tree 的 topological sort 顺序做 edge relaxation，即可在 $O(|V|)$ 时间内算出从 $s$ 出发的最小 weight paths。由于 $G$ 只有一个 cycle，我们的策略是：先删掉一条边把这个 cycle 打断，再在得到的 tree 上求 $s$ 到 $t$ 的最小 weight path。
>
> 首先，从 $s$ 出发在 $O(|V|)$ 时间（$|E| = |V|$）做深度优先搜索，找出 cycle 上距 $s$ 最近的顶点 $v$。cycle 的一条边 $e_1$ 不会出现在 DFS 返回的 tree 中（它是一条指向 $v$ 的 back edge），而 cycle 的另一条与 $v$ 关联的边则是一条单独的 outgoing DFS tree edge $e_2$。若 $s$ 在 cycle 上，则 $v = s$；否则从 $s$ 到 $v$ 的唯一 path 不含 $e_1$ 也不含 $e_2$。
>
> 从 $s$ 到 $t$ 的最短路不可能同时走 $e_1$ 与 $e_2$，否则该 path 会至少两次访问 $v$，即穿过一个正权 cycle。删掉 $e_1$ 或删掉 $e_2$ 都会得到一棵 tree，其中至少有一棵含有从 $s$ 到 $t$ 的最小 weight path。于是对两棵树各用上面的 algorithm 求 $s$ 到 $t$ 的最小 weight path，返回两者中的较小者，总时间 $O(|V|)$。

---

## Problem 3. Doh!-nut（S18 Quiz 2，甜甜圈）

Momer 刚在 FingSprield 发电厂（位置 $p$）下班，需要开车回位置 $h$ 的家。但途中若他的驾车路线曾经进入距某家 doughnut shop $k$ 的 driving distance 以内，他就会停下来吃甜甜圈，妻子 Harge 就会生气。FingSprield 可建模为 $n$ 个地点、若干对地点之间由已知车程的双向道路相连（可假设没有一个地点连接超过五条道路），另外还知道城中 $d$ 家 doughnut shops 的位置。描述一个 $O(n\log n)$ 时间 algorithm，找出从发电厂回家、且始终避开「距某家甜甜圈店车程 $k$ 以内」的最短驾车路线（或判定不存在）。

> **Solution：** 构造图 $G$：$n$ 个城市地点各一个 vertex；若两地之间有道路，则连一条 undirected edge，weight 为该道路的正长度。每个 vertex 的 degree 由常数（5）界定，故 $G$ 的边数为 $O(n)$。
>
> 首先找出距某家 doughnut shop 位置在车程 $k$ 以内的 vertices：建一个 auxiliary vertex $x$，从 $x$ 向每个 doughnut shop 位置连一条 weight 为 0 的 outgoing edge，然后从 $x$ 跑 Dijkstra。把所有「从 $x$ 的最短路小于或等于 $k$」的 vertices 从图中删掉，得到 $G' \subseteq G$。若 $p$ 或 $h$ 不在 $G'$ 中，则不存在路线。否则在 $G'$ 中从 $p$ 跑 Dijkstra：若到 $h$ 无 path，则不存在合法路线；否则 Dijkstra 求出 $p$ 到 $h$ 的最短 path，通过 parent pointers 返回它。
>
> 该 algorithm 跑两次 Dijkstra。两个图的规模都是 $O(|V|)$，所以 Dijkstra 用 $O(|V|\log|V|) = O(n\log n)$ 时间（例如用 binary heap 实现 priority queue）。

---

## Problem 4. Long Shortest Paths（长最短路）

给定 directed graph $G = (V,E)$，边权任意 $w : E \to \mathbb{Z}$，以及两个顶点 $s, t \in V$，描述一个 $O(|V|^3)$ 时间 algorithm 求从 $s$ 到 $t$、且**至少含 $|V|$ 条边**的任意 path 的最小 weight。

> **Solution：** 策略是对每个 $v \in V$ 计算两个中间量：
>
> 1. $w_1(v)$：从 $s$ 到 $v$、**恰好**用 $|V|$ 条边的任意 path 的最小 weight；
> 2. $w_2(v)$：从 $v$ 到 $t$、用任意条边的任意 path 的最小 weight。
>
> 先算 (1)：模仿 Bellman-Ford 造一个 duplicated graph，但**不加**「停在某顶点」的那类边。具体构造 $G_1$：
>
> - 对每个 $v \in V$ 建 $|V| + 1$ 个 vertices：vertex $v_k$（$k \in \{0,\ldots,|V|\}$）表示「从 $s$ 出发沿含 $k$ 条边的 path 到达 $v$」；
> - 对每条边 $(u,v) \in E$、每个 $k \in \{1,\ldots,|V|\}$ 建一条同 weight 的边 $(u_{k-1}, v_k)$。
>
> 于是 $G_1$ 中从 $s_0$ 到任一 $v_{|V|}$ 的 path 对应 $G$ 中从 $s$ 到 $v$、恰好经过 $|V|$ 条边的 path。所以在 $G_1$ 中从 $s_0$ 解 SSSP，就得到「恰好 $|V|$ 条边」到各顶点的最小 weight。该图是 acyclic 的，规模为 $O(|V|(|V| + |E|)) = O(|V|^3)$，故可用 DAG relaxation 在 $O(|V|^3)$ 时间内解 $G_1$ 上的 SSSP。
>
> 再算 (2)：由 $G$ 造一个新图 $G_2$，把每条边都反向。于是 $G$ 中每条到 $t$ 的 path 都对应 $G_2$ 中从 $t$ 出发的一条 path，故在 $G_2$ 中从 $t$ 解 SSSP，就得到 $G$ 中从 $v$ 到 $t$、任意条边的最小 weight；用 Bellman-Ford 可在 $O(|V||E|) = O(|V|^3)$ 时间内完成。
>
> 算出之后，在所有 $v \in V$ 上取 $w_1(v) + w_2(v)$ 的最小值，就是 $G$ 中从 $s$ 到 $t$、至少含 $|V|$ 条边的任意 path 的最小 weight——因为每条这样的 path 都可以分解成「前 $|V|$ 条边」加「剩余部分」。这个循环 $O(|V|)$，故总时间 $O(|V|^3)$。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
