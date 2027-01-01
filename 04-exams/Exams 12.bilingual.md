# Quiz 3 Review（第三次小测复习）

> Introduction to Algorithms: 6.006，Massachusetts Institute of Technology
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## Scope（范围）

- Quiz 1 与 Quiz 2 的内容仍在 fair game（可考范围）内，但不重点强调。
- 4 讲 dynamic programming（动态规划）：L15–L18；2 个 Problem Sets：PS7–PS8。
- Recursive framework（SRTBOT，递归框架）。
- Dynamic Programming 的关键：subproblem dependencies 相互重叠（overlap），形成 DAG。

---

## Recursive Framework（SRT BOT，递归框架）

### 1. Subproblem definition（子问题定义）

- 用文字描述 subproblem 的含义，以参数 $x \in X$ 表达。
- 常常是输入的子集：sequence 的 prefixes（前缀）、suffixes（后缀）、contiguous substrings（连续子串）。
- 常常要把多个输入上的可能子集做笛卡尔积（multiply possible subsets across multiple inputs）。
- 常常通过维护某种 auxiliary state（辅助状态）来「记住」信息，即 expansion（扩维）。
- 常常按问题空间中整数的状态来扩维（若这样做，往往就是 pseudopolynomial 的）。

### 2. Relate recursively（递归关联）

- 把 subproblem 的解递归地关联起来：$x(i) = f(x(j),\ldots)$，其中 $j < i$（一个或多个）。
- 找出关于 subproblem 解的一个 question，回答它能让你归约到更小的 subproblems；然后对该 question 的所有可能答案做 local brute-force（局部暴力枚举）。

### 3. Topological order（拓扑序）

- 论证该 relation 是 acyclic 的（它定义了「更小」的 subproblems），即 subproblems 构成 DAG。

### 4. Base cases（基本情况）

- 对所有（可达的）独立 subproblems，给出 relation 失效处的解。

### 5. Original problem（原问题）

- 说明如何由 subproblem 的解算出原问题的解。
- 可以用 parent pointers 还原真正的解，而不只是 objective function（目标函数值）。

### 6. Time analysis（时间分析）

```math
\sum_{x \in X} \mathrm{work}(x)
```

或若对所有 $x \in X$ 都有 $\mathrm{work}(x) = O(W)$，则为 $|X| \cdot O(W)$。

- $\mathrm{work}(x)$ 度量的是 relation 中的 nonrecursive work（非递归工作量）；递归调用视作 $O(1)$。

---

## Problem 1. Future Investing（改编自 S18 PS9，未来投资）

Tiffany Bannen 偶然捡到一张来自未来时间旅行者掉落的 lottery chart（彩票图表），上面列出未来 $n$ 天的中奖号码与正整数 cash payouts（现金派彩）。Tiffany 想用这些信息赚钱，但担心若每天买中奖号码，lottery organizers（彩票组织者）会起疑。于是她决定不频繁地玩：**任意 7 天之内至多玩 2 次**。描述一个 $O(n)$ 时间 algorithm，求 Tiff 在未来 $n$ 天里通过「不频繁玩彩票」能赢得的彩票奖金最大值。

---

## Problem 2. Oh Charlie, Where Art Thou?（改编自 S18 PS9）

一个富裕家庭——Alice、Bob 和他们年幼的儿子 Charlie——正在环球航行，途中遭遇一场巨大风暴。Charlie 被抛入海中，据推测已溺亡。二十年后，一名男子来找 Alice 与 Bob，自称是 Charlie。Alice 与 Bob 又激动又怀疑，于是向基因检测公司 46AndThee 订购了 DNA matching test（DNA 亲子鉴定）。给定 Alice、Bob、Charlie 三段长度均为 $n$ 的 DNA 序列，检测中心按如下方式判定血缘：若 Charlie 的 DNA 可以 partition（划分）成两个长度相等的（不一定连续的）subsequences（子序列），其中一个为 Alice 的 DNA 的 subsequence，另一个为 Bob 的 DNA 的 subsequence，则 Charlie 是他们的儿子。例如，设 Alice 的 DNA 为 `AATT`、Bob 的为 `CCGG`。若 Charlie 的 DNA 是 `CATG`，他会被判定为儿子，因为 `CATG` 可以划分成不相交的子序列 `CG` 与 `AT`，分别（按顺序）是 Alice 与 Bob 的 DNA 的 subsequences。然而，若 Charlie 的 DNA 是 `AGTC`，他会被判为冒充者。描述一个 $O(n^4)$ 时间 algorithm 判定 Charlie 是否为骗子。

---

## Problem 3. Sweet Tapas（改编自 S18 Final，甜点小菜）

Obert Ratkins 正在一家高档 tapas bar（小食吧）吃晚饭，他会点很多小盘菜。菜单上有 $n$ 盘食物，第 $i$ 盘的信息由三元组非负整数 $(v_i, c_i, s_i)$ 给出：这盘菜的 volume（体积）$v_i$、calories（卡路里）$c_i$、sweetness（甜度）$s_i \in \{0,1\}$（$s_i = 1$ 表示甜，$s_i = 0$ 表示不甜）。Obert 在节食：这顿饭他想摄入不超过 $k$ 卡路里，但又想把肚子尽量填满。他还想点**恰好 $s < n$ 盘甜菜**，且同一道菜不点两次。描述一个 $O(nks)$ 时间 algorithm，求出在节食约束下 Obert 能吃掉的最大食物 volume。

---

## Problem 4. Gokemon Po（改编自 S18 Final）

Kash Etchum 想玩一款新的 augmented reality（增强现实）游戏 Gokemon Po。目标是抓齐 $n$ 只怪物，它们分布在城中特定地点。怪物必须按特定顺序获得：在 Kash 能获得怪物 $m_i$ 之前，她必须已经获得所有 $j < i$ 的怪物 $m_j$。要获得怪物 $m_i$，Kash 可以花正整数 $c_i$ 美元在游戏内购买，也可以免费在该怪物所在地点抓住它。若 Kash 不在该怪物所在地点，她就得付钱叫 ride share（网约车）把她送过去。通过 ride sharing 从怪物 $m_i$ 所在地到怪物 $m_j$ 所在地的最小可能交通费用记作正整数 $s(i,j)$。给定游戏内购买的价格表与所有怪物两两之间的 ride sharing 费用表，描述一个 $O(n^2)$ 时间 algorithm 求出 Kash 抓齐全部 $n$ 只怪物所需的最少金钱，假设她起点就在怪物 $m_1$ 所在地。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
