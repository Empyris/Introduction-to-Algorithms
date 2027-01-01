# Quiz 1 Review（第一次小测复习）

> Introduction to Algorithms: 6.006，Massachusetts Institute of Technology
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## High Level（总纲）

- 需要以 constant-sized 的代码，正确且高效地解决规模为 $n$ 的大问题。
- Analyzing running time（分析运行时间）：怎么数？
  - Asymptotics（渐近记号）；
  - Recurrences（递归式）：substitution（代入法）、tree method（递归树法）、Master Theorem（主定理）；
  - Model of computation（计算模型）：Word-RAM、Comparison（比较模型）。
- 怎么解一个 algorithms 问题：
  - **归约**到你已经会解的问题：
    - 用你已知的 algorithm（例如 sort）；
    - 用你已知的 data structure（例如 search）。
  - **设计全新的 recursive algorithm**（更难，主要在 6.046 讲）：
    - Brute Force（暴力）；
    - Decrease & Conquer（减治）；
    - Divide & Conquer（分治，如 merge sort）；
    - Dynamic Programming（动态规划，6.006 后面会讲！）；
    - Greedy / Incremental（贪心 / 增量）。

---

## Algorithm: Sorting（算法：排序）

把你的问题归约到一个你已经会解的问题，用已知的 algorithms。你应当知道下面每个 sorting algorithm 是怎么实现的，并且能针对具体任务挑对算法。

| Algorithm | Time $O(\cdot)$ | In-place? | Stable? | Comments |
|---|---|---|---|---|
| Insertion Sort | $n^2$ | Y | Y | $O(nk)$ for k-proximate† |
| Selection Sort | $n^2$ | Y | N | $O(n)$ swaps |
| Merge Sort | $n\log n$ | N | Y | stable, optimal comparison |
| AVL Sort | $n\log n$ | N | Y | good if also need dynamic |
| Heap Sort | $n\log n$ | Y | N | low space, optimal comparison |
| Counting Sort | $n + u$ | N | Y | $O(n)$ when $u = O(n)$ |
| Radix Sort | $n + n\log_n u$ | N | Y | $O(n)$ when $u = O(n^c)$ |

> 原表在文字层中整列上移一行（第一行的三个格子跑到了表头之上），上表按各算法的标准属性还原；In-place 与 Stable 两列属推定（†）。

- k-proximate：若每个 item 距离它排序后应在的位置不超过 $k$，insertion sort 只需要 $O(nk)$。
- 「optimal comparison」指达到 comparison model 下 $\Omega(n\log n)$ 的下界。

---

## Data Structures（数据结构）

把问题归约为「用一个 data structure 存一组 items，并高效支持某些 search 与 dynamic operations」。你应当知道下面每个 data structure 是怎么实现它所支持的 operations 的，并且能针对具体任务挑对 data structure。

**Sequence data structures**（序列数据结构）支持 extrinsic operations（外在操作）：维护、查询、修改施加在 items 上的**外部给定顺序**。

| Sequence Data Structure | Container `build(X)` | Static `get_at(i)` / `set_at(i,x)` | Dynamic：`insert_first` / `delete_first` | Dynamic：`insert_last` / `delete_last` | Dynamic：`insert_at(i)` / `delete_at(i)` |
|---|---|---|---|---|---|
| Array | $n$ | $1$ | $n$ | $n$ | $n$ |
| Linked List | $n$ | $n$ | $1$ | $1$ | $n$ |
| Dynamic Array | $n$ | $1$ | $n$ | $1^{(a)}$ | $n$ |
| Sequence AVL | $n$ | $\log n$ | $\log n$ | $\log n$ | $\log n$ |

> 原表列头与数据行在文字层中错位（各结构的数字串整体上移），上表按 6.006 的标准复杂度还原（†）；上标 $(a)$ 表示 amortized。

**Set data structures**（集合数据结构）支持 intrinsic operations（内在操作）：依据 items **本身**（即每个 item 关联的 unique key）来维护、查询、修改这组 items。

| Set Data Structure | Container `build(X)` | Static `find(k)` | Dynamic：`insert(x)` / `delete(k)` | Order：`find_min()` / `find_max()` | Order：`find_prev(k)` / `find_next(k)` |
|---|---|---|---|---|---|
| Array | $n$ | $n$ | $n$ | $n$ | $n$ |
| Sorted Array | $n\log n$ | $\log n$ | $n$ | $1$ | $\log n$ |
| Direct Access Array | $u$ | $1$ | $1$ | $u$ | $u$ |
| Hash Table | $n^{(e)}$ | $1^{(e)}$ | $1^{(a)(e)}$ | $n$ | $n$ |
| Set AVL | $n\log n$ | $\log n$ | $\log n$ | $\log n$ | $\log n$ |

> 同上，原表行错位，此处按标准复杂度还原（†）；$(e)$ 指 expected，$(a)$ 指 amortized，$u$ 是 key universe（键空间）大小。

**Priority Queues**（优先队列）只支持 Set operations 中有限的一部分。

| Priority Queue Data Structure | `build(X)` | `insert(x)` | `delete_max()` | `find_max()` |
|---|---|---|---|---|
| Dynamic Array | $n$ | $1^{(a)}$ | $n$ | $n$ |
| Sorted Dyn. Array | $n\log n$ | $n$ | $1^{(a)}$ | $1$ |
| Set AVL | $n\log n$ | $\log n$ | $\log n$ | $\log n$ |
| Binary Heap | $n$ | $\log n^{(a)}$ | $\log n^{(a)}$ | $1$ |

> 原表行错位，按标准复杂度还原（†）。

---

## Problem Solving（解题策略）

### Testing Strategies（应试策略）

- 先把每道题读一遍，按自己的把握程度排序。
- 大多数题目，两句话以内就能拿到约 50% 的分数。
- 把一半题目做**好**，通常优于把全部题目做**糟**。

### Types of problems（题型）

| Type | Internals | Externals | Tests understanding of |
|---|---|---|---|
| Mechanical | Y | N | how core material works |
| Reduction | N | Y | how to apply core material |
| Modification | Y | Y | how to adapt core material（augmentation、divide & conquer、amortization 等） |

> 原表最后一行说明跨行渲染，文字层顺序被打散；上表按语义合并回同一行（†）。

**要问自己的问题：**

- 这是 Mechanical、Reduction 还是 Modification 型题目？
- 这题是关于 data structures 的？sorting 的？还是两者都有？
- 如果是 data structures，需要支持 Sequence ops 吗？Set ops 吗？还是都要？
- 卡住时，有没有简单办法先拿到一个 correct 但 inefficient 的 algorithm？

**出现下面这些信号时，要反问自己：**

- 你正试图算 decimals、rationals 或 real numbers；
- 你对每个答案都用 Radix sort；
- 你用一个**不是 subtree property** 的东西去 augment 一棵 binary tree。

### Data Structures Problems（数据结构类题目）

- 先用 Sorting 或 Set / Sequence interfaces 把问题解出来，再决定选哪个 algorithm / data structure。
- 描述你用的**全部** data structures（包括它们存什么数据）以及它们的 invariants（不变式）。
- 用你的 data structures 实现题目要求的**每一个** operation。
- 把解答的各部分**分开并标注清楚**！

---

## Problem 1. Restaurant Lineup（S19 Q1，餐厅排队）

人气餐厅 Criminal Seafood 不接受 reservation（预订），而是维护一张 wait list（等位表）：在表上待得更久的顾客先入座。有时顾客决定去别处吃，餐厅必须把他们从 wait list 中移除。假设每位顾客名字互不相同，且没有两位顾客在完全相同的时刻被加入 wait list。设计一个 database 帮 Criminal Seafood 维护 wait list，支持以下 operations，**每个都要 $O(1)$ 时间**。并说明每个 operation 的 running time 属于 worst-case、amortized 还是 expected。

| Operation | 语义 |
|---|---|
| `build()` | 初始化一个空 database |
| `add_name(x)` | 把名字 $x$ 加到 wait list 的尾部（back） |
| `remove_name(x)` | 把名字 $x$ 从 wait list 中移除 |
| `seat()` | 从 wait list 的头部（front）移除并返回该顾客的名字 |

> 原表 operations 与说明两列错位一行，上表按语义还原（†）。

---

## Problem 2. Rainy Research（S19 Q1，雨天研究）

Mether Wan 是一位研究全球降雨的科学家。Mether 经常收到一大批已部署 sensor（传感器）传来的 data measurements（数据测量）。每条测量是一个三元组 $(r, \ell, t)$，其中 $r$ 是在纬度 $\ell$、时刻 $t$ 测得的正降水量。纬度 $\ell$ 自时刻 $t$ 起的 peak rainfall（峰值降雨）定义为：所有纬度 $\ell$、时刻大于或等于 $t$ 的测量中的最大降水量（若不存在这样的测量则为 0）。描述一个 database 存储 Mether 的 sensor data，支持以下 operations，每个都在 worst-case $O(\log n)$ 时间内完成，$n$ 是 operation 发生时 database 中的 measurement 数。

| Operation | 语义 |
|---|---|
| `build()` | 初始化一个空 database |
| `record_data(r, \ell, t)` | 加入一条在纬度 $\ell$、时刻 $t$ 的降水量测量 $r$ |
| `peak_rainfall(\ell, t)` | 返回纬度 $\ell$ 自时刻 $t$ 起的 peak rainfall |

> 原表 operations 与说明两列错位一行，上表按语义还原（†）；原文把纬度符号排版为 $\ell$，文字层抽成反引号 `` ` ``。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
