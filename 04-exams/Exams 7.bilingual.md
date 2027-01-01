# 6.006 Quiz 2（第二次小测）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 90 分钟，满分 90 分。不要在任何一题上停留太久。先浏览全部题目（skim），再按最能推进的顺序动手。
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

**（b）[1 point]** 在每一页顶端写下你的名字。

---

## Problem 2. [16 points] Exact Edges（恰好 k 条边）

给定一个带权有向图（weighted, directed graph）$G = (V, E, w)$，边权可正可负；再给定某个顶点 $v \in V$。请描述一个 $O(k|E|)$ 时间的 algorithm，返回**包含顶点 $v$ 且恰好有 $k$ 条边**的任意 cycle（环）的最小 weight；若不存在这样的 cycle 则返回不存在。

请回想：cycle 可以重复顶点与边。

---

## Problem 3. [18 points] Color Cost（颜色代价）

图的 3-color labeling（三色标号）把每条边映射到 red、green 或 blue 之一。一条 3-color labeled path 的 color cost 定义为：它的 path weight，加上每**改变一次颜色**就计入的正整数 $w_c$。

例如在下图（含四个顶点 $\{a,b,c,d\}$，一条 weight 为 $w_1$ 的 blue 边 $(a,b)$、一条 weight 为 $w_2$ 的 red 边 $(b,c)$、以及一条 weight 为 $w_3$ 的 blue 边 $(c,d)$）中，path $(a,b,c,d)$ 的 color cost 为 $w_1 + w_2 + w_3 + 2w_c$，因为该 path 改变了两次颜色。

```
a --w1(blue)-- b --w2(red)-- c --w3(blue)-- d
```

[Figure 1：原文为一条四顶点链 $a \to b \to c \to d$，三段边依次为 blue、red、blue，weight 分别为 $w_1, w_2, w_3$；上图为文字化重建。]

给定一个只含正边权的 connected, weighted, undirected graph $G = (V,E,w)$ 的 3-color labeling $c : E \to \{\text{red}, \text{green}, \text{blue}\}$，再给定两个顶点 $s, t \in V$，请描述一个 efficient algorithm 返回一条从 $s$ 到 $t$、color cost 最小的 path。（「efficient」的意思是：更快且 correct 的 algorithm 得分高于更慢的。）

---

## Problem 4. [18 points] Orkscapade（兽人历险）

Ranger（游侠）Raargorn 需要把一封信从家乡 Tina's Mirth 送到 Riverdell，但 Midgard 的城镇已被一支 $k$ 个 Orks（兽人）的军队占领。Raargorn 有一张 Midgard 的地图：$n$ 个城镇与 $3n$ 条道路，每条道路双向连接一对城镇。Scouts（斥候）已查明每个城镇 $i$ 驻扎的 Orks 数量 $r_i \ge 1$（每个城镇至少驻扎一个 Ork）。请描述一个 $O(k)$ 时间的 algorithm，找出一条从 Tina's Mirth 到 Riverdell 的 path，使 Raargorn 沿途在城镇中遇到的总 Orks 数最少。

更慢但 correct 的 algorithm 也能得 partial credit，例如 $O(k\log k)$ 或 $O(nk)$。

---

## Problem 5. [18 points] Count Cycles（数环）

若对每个顶点 $v \in V$，$G$ 中从 $v$ 可达的 simple negative-weight cycle（简单负权环）至多一个，则称 weighted directed simple graph（带权有向简单图）$G = (V,E,w)$ 是 cycle-sparse（环稀疏）的。给定一个 cycle-sparse graph，请描述一个 $O(|V|^3)$ 时间的 algorithm 返回 $G$ 中 negative-weight cycles 的**个数**。

> 1 回想：若一个 cycle 访问任一顶点至多一次，则称它是 simple 的。

---

## Problem 6. [18 points] Bellham's Fjord（Bellham 的峡湾）

Gralexandra Bellham 想开她的 electric car（电动车）在挪威从 Oslo 的某地 $s$ 出发，前往某处风景优美的 Fjord（峡湾）所在地 $t$。她有挪威 $n$ 个地点的地图，以及直接连接这些地点的 $O(n)$ 条 one-way roads（单向道路）。

- 每个地点 $x$ 标有它高于海平面的（正或负）整数 height（高度）$h(x)$。
- 她的车有 regenerative braking（再生制动），下坡时可发电。每条从地点 $x$ 到 $y$ 的道路标有整数 energy（能量）$J(x,y)$：沿该路行驶时，电动车会消耗（正值）或产生（负值）这部分能量。
- 由物理定律，$J(x,y)$ 总是严格大于地点 $x$ 与 $y$ 之间的 potential energy（势能）差，即
  ```math
  J(x,y) > m \cdot g \cdot (h(y) - h(x))
  ```
  其中 $m$ 是车质量，$g$ 是重力加速度。

她的车电池容量极大：$b > 2nk$，其中 $k$ 是任意道路的 $|J(x,y)|$ 的最大值。假设她从 $s$ 出发时电量是容量的一半，即 $\lfloor b/2 \rfloor$，请描述一个 $O(n\log n)$ 时间的 algorithm，判定 Bellham 到达 $t$ 时电池中最多能有多少能量。更慢但 correct 的 algorithm 也能得 partial credit，例如 $O(n^2)$。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 3，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸写更长的解答，但务必在题目所在页写上「Continued on S1」（对应 S2、S3）。原文附 3 张同样格式的草稿页，此处合并记录一次，版面结构按原文保留 S1–S3。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
