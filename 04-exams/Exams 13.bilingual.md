# Quiz 3 Review（第三次小测复习·含解答）

> Introduction to Algorithms: 6.006，Massachusetts Institute of Technology
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## Scope（范围）

- Quiz 1 与 Quiz 2 的内容仍在 fair game 内，但不重点强调。
- 4 讲 dynamic programming：L15–L18；2 个 Problem Sets：PS7–PS8。
- Recursive framework（SRTBOT）。
- Dynamic Programming 的关键：subproblem dependencies 相互重叠，形成 DAG。

---

## Recursive Framework（SRT BOT）

### 1. Subproblem definition（子问题定义）

- 用文字描述 subproblem 的含义，以参数 $x \in X$ 表达。
- 常常是输入的子集：sequence 的 prefixes、suffixes、contiguous substrings。
- 常常要把多个输入上的可能子集做笛卡尔积。
- 常常通过维护 auxiliary state 来「记住」信息（expansion）。
- 常常按问题空间中整数的状态来扩维（pseudopolynomial？）。

### 2. Relate recursively（递归关联）

- $x(i) = f(x(j),\ldots)$，其中 $j < i$（一个或多个）。
- 找出关于 subproblem 解的一个 question，回答它能归约到更小的 subproblems；然后对该 question 的所有可能答案做 local brute-force。

### 3. Topological order（拓扑序）

- 论证 relation 是 acyclic 的（定义「更小」的 subproblems），subproblems 构成 DAG。

### 4. Base cases（基本情况）

- 对所有（可达的）独立 subproblems，给出 relation 失效处的解。

### 5. Original problem（原问题）

- 说明如何由 subproblem 的解算出原问题的解。
- 可以用 parent pointers 还原真正的解，而不只是 objective function 值。

### 6. Time analysis（时间分析）

```math
\sum_{x \in X} \mathrm{work}(x)
```

或若对所有 $x \in X$ 都有 $\mathrm{work}(x) = O(W)$，则为 $|X| \cdot O(W)$。$\mathrm{work}(x)$ 度量 relation 中的 nonrecursive work；递归调用视作 $O(1)$。

---

## Problem 1. Future Investing（改编自 S18 PS9，未来投资）

Tiffany Bannen 偶然捡到一张来自未来的 lottery chart，上面列出未来 $n$ 天的中奖号码与正整数 cash payouts。她想用这些信息赚钱，但担心每天买中奖号码会引起 lottery organizers 怀疑。于是她决定不频繁地玩：**任意 7 天之内至多玩 2 次**。描述一个 $O(n)$ 时间 algorithm，求 Tiff 在未来 $n$ 天里能赢得的最大彩票奖金。

> **Solution：**
>
> **1. Subproblems**
> - 令 $L(i)$ 表示在第 $i$ 天玩彩票的 cash payout，$i \in \{1,\ldots,n\}$。
> - 需要记住最近两次游玩（等价地，记住对未来游玩的限制）。
> - $x(i,j)$：在从第 $i$ 天到第 $n$ 天的后缀上玩彩票能赢的最大奖金，假设在第 $i$ 天玩、且下一次允许玩的日子是第 $i + j$ 天。
> - 其中 $i \in \{1,\ldots,n\}$，$j \in \{1,\ldots,6\}$。
>
> **2. Relate**
> - Tiffany 会在未来某天再玩。猜！
> - 从不超过 11 天不玩从来不是 optimal 的：因为第 6 天玩也是合法的，而且会严格增加奖金。
> - 下一次玩可以在第 $i + k$ 天，$k \in \{j,\ldots,11\}$。
> - 若下一次玩在第 $i+k$ 天且 $k \in \{1,\ldots,6\}$，则下一次允许玩的日子是第 $i+7$ 天。
> - 若下一次玩在第 $i+k$ 天且 $k \in \{7,\ldots,11\}$，则下一次允许玩的日子是第 $i+k+1$ 天。
>
> ```math
> x(i,j) = L(i) + \max\{\, x(i+k,\ \max\{1,\ 7-k\})\ \mid\ k \in \{j,\ldots,11\},\ i+k \le n \,\}
> ```
>
> 注：原文这一行的 $k$ 起点印作 $\{i,\ldots,11\}$，与紧接着上文的「下一次玩可以在第 $i+k$ 天，$k \in \{j,\ldots,11\}$」矛盾；按语义应取 $j$（下一盘最早只能在 $i+j$ 天），此处按后者写并标注（†）。
>
> **3. Topo**
> - subproblems $x(i,j)$ 只依赖严格更大的 $i$，故 acyclic。
>
> **4. Base**
> - $x(n,j) = L(n)$ 对所有 $j \in \{1,\ldots,6\}$。
>
> > 原文此处写作 $x(n,j) = L(i)$，按其语义应为 $L(n)$：到达第 $n$ 天就只剩这一天的 payout（†）。
>
> **5. Original**
> - 用 recursive top down 或 iterative bottom up 解 subproblems。
> - 猜第一次玩（在前七天之内）。
> - 原问题的解为 $\max\{\, x(i,1) \mid i \in \{1,\ldots,7\} \,\}$。
> - （可存 parent pointers 以还原具体在哪几天玩。）
>
> **6. Time**
> - 子问题个数：$6n$；每个 subproblem 工作量 $O(1)$；原问题 $O(1)$。
> - 总 running time $O(n)$。

---

## Problem 2. Oh Charlie, Where Art Thou?（改编自 S18 PS9）

一个富裕家庭——Alice、Bob 和他们年幼的儿子 Charlie——环球航行时遭遇巨大风暴，Charlie 被抛入海中，据推测已溺亡。二十年后，一名男子自称是 Charlie。Alice 与 Bob 又激动又怀疑，向基因检测公司 46AndThee 订购 DNA matching test。给定三段长度均为 $n$ 的 DNA 序列，检测中心按如下方式判定血缘：若 Charlie 的 DNA 可以 partition 成两个长度相等的（不一定连续的）subsequences，其中一个为 Alice 的 DNA 的 subsequence，另一个为 Bob 的 DNA 的 subsequence，则 Charlie 是他们的儿子。例如 Alice 为 `AATT`、Bob 为 `CCGG`，若 Charlie 为 `CATG`，他会被判为儿子，因为 `CATG` 可划分成不相交的子序列 `CG` 与 `AT`，分别是 Alice 与 Bob 的 DNA 的 subsequences；若 Charlie 为 `AGTC`，则会被判为冒充者。描述一个 $O(n^4)$ 时间 algorithm 判定 Charlie 是否为骗子。

> **Solution：**
>
> **1. Subproblems**
> - 令 $A$、$B$、$C$ 分别为 Alice、Bob、Charlie 的长度 $n$ 的 DNA 序列。
> - 目标是把 $A$ 与 $B$ 的某些字符匹配到 $C$ 的**全部**字符上。
> - $x(i,j,k_i,k_j)$：若能把 suffix $A[i:]$ 中长度为 $k_i$ 的 subsequence 与 suffix $B[j:]$ 中长度为 $k_j$ 的 subsequence 匹配到 suffix $C[(n-k_i-k_j):]$（即含最后 $k_i + k_j$ 个字符的那段 suffix）的全部字符上，则为 true，否则为 false。
> - 其中 $i,j \in \{0,\ldots,n\}$，$k_i,k_j \in \{0,\ldots,n/2\}$（假设 $n$ 为偶数）。
>
> **2. Relate**
> - 必须匹配字符 $C[n-k_i-k_j]$；若 $A[i] = C[n-k_i-k_j]$ 或 $B[j] = C[n-k_i-k_j]$，则递归到剩下的部分。
> - 或者不用 $A[i]$ 也不用 $B[j]$。
>
> ```math
> x(i,j,k_i,k_j) = \bigvee
> \begin{cases}
> x(i+1,\ j,\ k_i+1,\ k_j) & \text{if } A[i] = C[n-k_i-k_j] \text{ and } k_i > 0 \\
> x(i,\ j+1,\ k_i,\ k_j+1) & \text{if } B[j] = C[n-k_i-k_j] \text{ and } k_j > 0 \\
> x(i+1,\ j,\ k_i,\ k_j) & \text{if } i < n \\
> x(i,\ j+1,\ k_i,\ k_j) & \text{if } j < n
> \end{cases}
> ```
>
> **3. Topo**
> - subproblem $x(i,j,k_i,k_j)$ 只依赖严格更小的 $i+j$，故 acyclic。
>
> **4. Base**
> - $x(n,n,0,0)$ 为 true（全部匹配完毕！）。
> - 若 $k_i > 0$，则 $x(n,j,k_i,k_j)$ 为 false（$A$ 中已无字符）。
> - 若 $k_j > 0$，则 $x(i,n,k_i,k_j)$ 为 false（$B$ 中已无字符）。
>
> **5. Original**
> - 用 recursive top down 或 iterative bottom up 解 subproblems。
> - 原问题的解为 $x(0,0,n/2,n/2)$。
>
> > 原文此处写作 $x(n,n,n/2,n/2)$；按 $x$ 的定义（$i,j$ 从 $0$ 递增、base 在 $n$）应为 $x(0,0,n/2,n/2)$（†）。
>
> **6. Time**
> - 子问题个数：$O(n^4)$；每个 subproblem 工作量 $O(1)$。
> - 总 running time $O(n^4)$。

---

## Problem 3. Sweet Tapas（改编自 S18 Final，甜点小菜）

Obert Ratkins 在一家高档 tapas bar 吃晚饭，会点很多小盘菜。菜单上有 $n$ 盘食物，第 $i$ 盘的信息由三元组非负整数 $(v_i, c_i, s_i)$ 给出：volume $v_i$、calories $c_i$、sweetness $s_i \in \{0,1\}$。Obert 在节食：想摄入不超过 $k$ 卡路里，但想把肚子尽量填满。他还想点**恰好 $s < n$ 盘甜菜**，且同一道菜不点两次。描述一个 $O(nks)$ 时间 algorithm 求最大可食 volume。

> **Solution：**
>
> **1. Subproblems**
> - $x(i,j,s')$：购买 plate $p_i$ 到 $p_{n-1}$ 这段 suffix 时，在至多用 $j$ 卡路里、恰好点 $s'$ 盘甜菜的条件下，能得到的最大 food volume。
> - 其中 $i \in \{0,\ldots,n\}$，$j \in \{0,\ldots,k\}$，$s' \in \{0,\ldots,s\}$。
>
> **2. Relate**
> - 要么点 plate $p_i$，要么不点。猜！
> - 若点 $p_i$，得到 $v_i$ 的 volume，但消耗 $c_i$ 卡路里。
> - 若 $p_i$ 是甜菜，则还需少点一盘甜菜。
>
> ```math
> x(i,j,s') = \max
> \begin{cases}
> v_i + x(i+1,\ j - c_i,\ s' - s_i) & \text{if } c_i \le j \text{ and } s_i \le s' \\
> x(i+1,\ j,\ s') & \text{always}
> \end{cases}
> ```
>
> **3. Topo**
> - subproblems $x(i,j,s')$ 只依赖严格更大的 $i$，故 acyclic。
>
> **4. Base**
> - $x(n,j,0) = 0$，对任意 $j$（没有更多盘子可吃）。
> - $x(n,j,s') = -\infty$，对 $s' > 0$ 与任意 $j$（没有更多盘子，却还需吃甜菜）。
>
> **5. Original**
> - 解由 $x(0,k,s)$ 给出。
>
> **6. Time**
> - 子问题个数：$O(nks)$；每个 subproblem 工作量 $O(1)$。
> - 总 running time $O(nks)$。

---

## Problem 4. Gokemon Po（改编自 S18 Final）

Kash Etchum 想玩 AR 游戏 Gokemon Po。目标是抓齐 $n$ 只怪物，它们分布在城中特定地点。怪物必须按特定顺序获得：在能获得 $m_i$ 之前，她必须已经获得所有 $j < i$ 的 $m_j$。要获得 $m_i$，她可以花正整数 $c_i$ 美元在游戏内购买，也可以免费在该怪物所在地点抓住它。若她不在该地点，就得付钱叫 ride share。从 $m_i$ 所在地到 $m_j$ 所在地的最小交通费用记作正整数 $s(i,j)$。给定游戏内购买价格表与所有怪物两两之间的 ride sharing 费用表，描述一个 $O(n^2)$ 时间 algorithm 求抓齐全部 $n$ 只怪物的最少花费，假设她起点就在 $m_1$ 所在地。

> **Solution：**
>
> **1. Subproblems**
> - $x(i,j)$：从位置 $m_j$ 出发，抓取怪物 $m_i$ 到 $m_n$ 的最小花费，其中 $j \le i$。
>
> **2. Relate**
> - 若已经在怪物所在地点，就免费抓住它！
> - 否则，要获得怪物 $m_i$，可以选择游戏内购买，也可以 ride-share 到其所在地。猜！
> - 若购买则花 $c_i$ 美元，否则需要从 $m_j$ ride share 到 $m_i$。
>
> ```math
> x(i,j) =
> \begin{cases}
> x(i+1,\ j) & \text{if } j = i \\
> \min\{\, c_i + x(i+1,\ j),\ \ s(j,i) + x(i,\ i) \,\} & \text{otherwise}
> \end{cases}
> ```
>
> **3. Topo**
> - subproblems $x(i,j)$ 只依赖严格更大的 $i+j$，故 acyclic。
>
> **4. Base**
> - $x(n+1,\ j) = 0$ 对任意 $j$（不抓任何怪物就没有花费）。
>
> **5. Original**
> - 解由 $x(1,1)$ 给出。
>
> **6. Time**
> - 子问题个数：$O(n^2)$；每个 subproblem 工作量 $O(1)$。
> - 总 running time $O(n^2)$。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
