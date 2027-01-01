# Quiz 2 Review（第二次小测复习）

> Introduction to Algorithms: 6.006，Massachusetts Institute of Technology
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## Scope（范围）

- Quiz 1 的内容仍在 fair game（可考范围）内，但不重点强调。
- 6 讲 graph 相关 lecture：L09–L14；2 个 Problem Sets：PS5–PS6。

---

## Graph Problems（图论问题清单）

- Graph reachability（图可达性）：用 BFS 或 DFS，$O(|E|)$ 时间。
- Graph exploration / connected components（图探索 / 连通分量）：用 Full-BFS 或 Full-DFS。
- Topological sort（拓扑排序）/ Cycle detection（环检测）：用 DFS。
- Negative-weight cycle detection（负权环检测）：用 Bellman-Ford。
- Single Source Shortest Paths（SSSP，单源最短路）：

| Graph | Weights | Name | SSSP Algorithm Running Time $O(\cdot)$ |
|---|---|---|---|
| DAG | Any | DAG Relaxation | $\lvert V \rvert + \lvert E \rvert$ |
| General | Unweighted | BFS | $\lvert V \rvert + \lvert E \rvert$ |
| General | Non-negative | Dijkstra | $\lvert V \rvert\log\lvert V \rvert + \lvert E \rvert$ |
| General | Any | Bellman-Ford | $\lvert V \rvert \cdot \lvert E \rvert$ |

> 原表列头「Restrictions / Graph / Weights / Name / Running Time」在文字层中被排成三行错位，上表按语义还原（†）。

- All Pairs Shortest Paths（APSP，全源最短路）：
  - 把某个 SSSP algorithm 跑 $|V|$ 次；
  - Johnson's algorithm 可在 $O(|V|^2\log|V| + |V||E|)$ 时间内解决带负权的 APSP。

---

## Graph Problem Strategies（图论题解题策略）

- 一定要用题目的 parameters 显式地描述你构造的图。
- 把问题转化为「求最短路 / 找环 / 拓扑排序 / 连通分量」等。
- 复制顶点（duplicate vertices）常常有用——用来把额外信息编码进顶点。
- 增加 auxiliary vertices / edges（辅助顶点或边）常常有用。
- 预处理图常常有用（例如把图的一部分删掉）。

---

## Graph Problem Common Mistakes（图论题常见错误）

- **定义你的图！** 清楚写出 vertices、edges、weights，并把它们的数量数清楚！
  - 例如：构造图 $G = (V,E)$，对每个……建一个 vertex，对每个……建一条 weight 为 $w$ 的有向边 $(u,v)$。
- 说明你**在解什么问题**，而不只是你用了什么 algorithm 去解。
  - 例如：从 $s$ 出发跑 DAG Relaxation 求 SSSP……
- 把你解的 graph problem **接回**原问题。
  - 例如：$G$ 中从 $s$ 到 $t$ 的 path 的 weight 对应某条驾车路线沿途所付的 tolls（通行费）之和，所以最小 weight 的 path 对应使 tolls 最小的路线。

---

## Problem 1. Counting Blobs（S18 Quiz 2，数色块）

图像是一个由黑白方形 pixels 组成的 2D grid，其中每个白色 pixel 都属于某个 blob（色块）。若两个白色 pixel 共享 grid 的一条边，则它们属于同一个 blob。黑色 pixels 不属于任何 blob。给定表示图像的 $n \times m$ array，描述一个 $O(nm)$ 时间 algorithm 统计图像中 blobs 的个数。

---

## Problem 2. Unicycles（S18 Quiz 2，单环图）

给定 connected undirected graph $G = (V,E)$，weights 严格为正 $w : E \to \mathbb{Z}^{+}$，且 $|E| = |V|$，描述一个 $O(|V|)$ 时间 algorithm 求出一条从顶点 $s$ 到顶点 $t$ 的最小 weight path。

---

## Problem 3. Doh!-nut（S18 Quiz 2，甜甜圈）

Momer 刚在 FingSprield 发电厂（位置 $p$）下班，需要开车回位置 $h$ 的家。但途中若他的驾车路线曾经进入距某家 doughnut shop（甜甜圈店）$k$ 的 driving distance（车程）以内，他就会停下来吃甜甜圈，他的妻子 Harge 就会生气。Momer 知道 FingSprield 的布局：可以建模为 $n$ 个地点、若干对地点之间由已知车程的双向道路相连（你可以假设没有一个地点连接超过五条道路），另外还知道城中 $d$ 家 doughnut shops 的位置。描述一个 $O(n\log n)$ 时间 algorithm，找出一条从发电厂回家、且始终避开「距某家甜甜圈店车程 $k$ 以内」的最短驾车路线（或判定不存在这样的路线）。

---

## Problem 4. Long Shortest Paths（长最短路）

给定 directed graph $G = (V,E)$，边权任意 $w : E \to \mathbb{Z}$，以及两个顶点 $s, t \in V$，描述一个 $O(|V|^3)$ 时间 algorithm 求出从 $s$ 到 $t$、且**至少含 $|V|$ 条边**的任意 path 的最小 weight。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
