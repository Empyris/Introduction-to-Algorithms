# 6.006 Quiz 1（第一次小测）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册（quiz booklet）。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 120 分钟，满分 120 分。不要在任何一题上停留太久。先浏览全部题目（skim），再按最能推进的顺序动手。
- 允许携带一张双面 letter-sized（信纸尺寸）的手写笔记。不允许 calculators、cell phones 及其他 programmable 或 communication devices。
- 把解答写在预留空白处。答题页会被扫描、按题拆分后分别评分。空白不够时写「Continued on S1」（或 S2、S3），并在考试末尾对应的 scratch page（草稿页）上续写。
- 不要把时间与纸张浪费在重新推导 lecture 或 recitation 里讲过的事实上，直接引用即可。
- 写 algorithm 时，清楚的英文描述就够，不要求 pseudo-code（伪代码）。但必须论证 correctness，并分析 asymptotic running time。即使没达到要求的 bound，correct 的低效解也有 partial credit。
- 仔细看每题的 instructions。视题目而定，不完整的答案也可能得 partial credit。

## 分值表（Points）

| Problem | Parts | Points |
|---|---|---|
| 1: Information | 2 | 2 |
| 2: Frequentest | 2 | 8 |
| 3: Haphazard Heaps | 2 | 10 |
| 4: Transforming Trees | 2 | 10 |
| 5: Sorting Sock | 4 | 20 |
| 6: Triple Sum | 1 | 15 |
| 7: Where am i? | 1 | 15 |
| 8: Methane Menace | 1 | 20 |
| 9: Vapor Invite | 1 | 20 |
| Total | | 120 |

`Name:` ＿＿＿＿＿＿＿＿＿＿＿＿　　`MIT Kerberos Username:` ＿＿＿＿＿＿＿＿＿＿＿＿

> 原表为合并单元格排版，行 7 的文字换行到两行（「7: Where am i?」），文字层顺序错乱；上表按语义还原（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

**（b）[1 point]** 在每一页顶端写下你的名字。

---

## Problem 2. [8 points] Frequentest（出现最频繁者，2 parts）

下面两个 Python function 都能正确求解这个问题：给定含 $n$ 个正整数的 array $X$，$X$ 中最大整数为 $k$，返回 $X$ 中出现次数最多的整数。

假设：Python list 用 dynamic array（动态数组）实现；Python dict 用 hash table 实现，且该 hash table 从 universal hash family 中随机选取 hash functions；`max(X)` 在 worst-case $O(|X|)$ 时间内返回 array $X$ 中的最大整数。对每个 function，用 $n$ 与 $k$ 表示它的 worst-case 与 expected running times。

**（a）[4 points]**

```python
def frequentest_a(X):
    k = max(X)
    H = {}
    for x in X:
        H[x] = 0
    best = X[0]
    for x in X:
        H[x] += 1
        if H[x] > H[best]:
            best = x
    return best
```

i. Worst-case: ＿＿＿＿＿＿＿＿　　ii. Expected: ＿＿＿＿＿＿＿＿

**（b）[4 points]**

```python
def frequentest_b(X):
    k = max(X)
    A = []
    for i in range(k + 1):
        A.append(0)
    best = X[0]
    for x in X:
        A[x] += 1
        if A[x] > A[best]:
            best = x
    return best
```

i. Worst-case: ＿＿＿＿＿＿＿＿　　ii. Expected: ＿＿＿＿＿＿＿＿

---

## Problem 3. [10 points] Haphazard Heap（乱序堆，3 parts）

Array $[A, B, C, D, E, F, G, H, I, J]$ 表示一个含 10 个 items 的 binary min-heap，其中每个 item 的 key 是 distinct integer。请指出该 array 中哪些 item 的 key 可能是：

**（a）** 最小的整数

**（b）** 第三小的整数

**（c）** 最大的整数

---

## Problem 4. [10 points] Transforming Trees（变换树，2 parts）

下面这棵树含 8 个 items，其中每个存储的 item 都是整数，且它就是自己的 key。

[Figure 1：原 PDF 为矢量排版的一棵二叉树，含 8 个节点，结构见下方代码块重建]

```
                93
        85              38
    23      63      11      13
17
```

（原 PDF 为矢量排版树：root 为 93；85、38 是 93 的两个孩子；23、63 是 85 的两个孩子；11、13 是 38 的两个孩子；17 是 23 的孩子。）

**（a）[6 points]** 假设上图所画的树是某个 binary max-heap $H$ 的 implicit tree（隐式树）。请给出 $H$ 的 array representation：先给出执行 operation `H.delete_max()` **之前**的，再给出**之后**的。

**（b）[4 points]** 改为假设上图原来的树是一棵 Sequence AVL Tree $S$（注意 Sequence data structures 是 zero-indexed 的）。$S$ 的叶子按 traversal order 依次存有 $(17, 63, 11, 13)$。对 $S$ 执行 operation `S.delete_at(3)`（含所有 rotations），然后按 traversal order 列出 operation 完成后 $S$ 叶子中存的 items。（不需要画树。）

---

## Problem 5. [20 points] Sorting Sock（分院袜，4 parts）

在 Wog Hearts School of Wizcraft and Witcherdry，$n$ 名新生由一件古老魔法器物 Sorting Sock（分院袜）分入四个 house（学院）。Sorting Sock 先按四个学院各自的 attribute 把这 $n$ 名学生排序，再用排序结果做判定。对下面每一 part，指出并论证哪种 sort 最 efficient。（这里「efficient」的意思是：更快且 correct 的 algorithm 得分高于更慢的。）

**（a）[5 points]** 对 House Puffle Huff，学生必须按 friend number 排序，即他们在其他 $n - 1$ 名新生中有多少朋友；这个数值可以在 $O(1)$ 时间算出。

**（b）[5 points]** 对 House Craven Law，学生必须按书本的重量排序。书本重量无法精确测量，但 Sorting Sock 有一台 scale（天平），可以在 $O(1)$ 时间内判定一堆书的总重量大于、小于还是等于另一堆书的总重量。

**（c）[5 points]** 对 House Driven Gore，学生必须按 bravery（勇气）排序。bravery 无法直接测量或量化，但对任意一群学生，Sorting Sock 可以在 $O(1)$ 时间内判定其中最勇敢的一个——例如给他们看一个很吓人的场景。

**（d）[5 points]** 对 House Leather Skin，学生必须按 magical lineage（魔法血统）排序：一名学生在此前 $3\lceil \lg n \rceil + 4$ 代内的祖先中有多少位是 magical 的。请回想：人类无论会不会魔法，上一代总是有两位父母，这一点不同于 binary tree node（至多一位 parent）。假设 Sorting Sock 可以在 $O(1)$ 时间内算出一名学生的 magical lineage。

---

## Problem 6. [15 points] Triple Sum（三数之和）

给定三个 array $A, B, C$，各含 $n$ 个整数，给出一个 $O(n^2)$ 时间 algorithm，判定是否存在某个 $a \in A$、某个 $b \in B$、某个 $c \in C$ 使其和为零，即 $a + b + c = 0$。并说明你的 running time 属于 worst-case、expected 还是 amortized。

---

## Problem 7. [15 points] Where Am i?（我在哪？）

给定一棵含 $n$ 个节点的 Sequence AVL Tree $T$，以及一个指向 $T$ 中节点 $v$ 的 pointer，描述一个 $O(\log n)$ 时间 algorithm 返回节点 $v$ 在 $T$ 的 traversal order 中的 index $i$（zero-indexed）。

（请回想：Sequence AVL Tree $T$ 中每个节点 $u$ 存有 item `u.item`、parent `u.parent`、left child `u.left`、right child `u.right`、subtree height `u.height`、subtree size `u.size`。）

---

## Problem 8. [20 points] Methane Menace（甲烷威胁）

FearBird 是一名 supervillain（超级反派），一直在 mahtoG City 的 methane gas pipe network（甲烷燃气管网）上打出小洞。该网络由 $n$ 根 pipe（管道）组成，每根 pipe 有一个 distinct positive integer 的 label。洞 $i$ 由一对正整数 $(p_i, d_i)$ 指定：$p_i$ 表示打洞的 pipe label，$d_i$ 表示该洞到 pipe $p_i$ 前端（front）的距离。假设同一根 pipe $p_i$ 上任意两个洞到前端的距离都不同。当发现一个新洞 $(p_i, d_i)$ 时，城市会收到一条 report（报告）并记录下来。

城市会按以下 priority scheme（优先规则）定期 patch（修补）洞：

- 若每根 pipe 至多有一个洞，则任选一个（存在的）洞修补；
- 否则，在同一根 pipe 上出现的洞对 $(p_i, d_i)$ 与 $(p_j, d_j)$（即 $p_i = p_j$）中，找出距离 $|d_i - d_j|$ 最小的一对，并修补其中之一。

请描述一个 database 支持以下 operations，其中 $k$ 是 operation 发生时网络中已记录但未修补的洞数。并说明 running time 属于 worst-case、expected 还是 amortized。

| Operation | 语义 | 时间要求 |
|---|---|---|
| `initialize(H)` | 用 $n$ 个洞 $H = \{(p_0,d_0),\ldots,(p_{n-1},d_{n-1})\}$ 初始化 database，每根 pipe 上恰有一个洞 | $O(n)$ |
| `report(p_i, d_i)` | 记录 pipe $p_i$ 上距离 $d_i$ 处存在一个洞 | $O(\log k)$ |
| `patch()` | 按上述 priority scheme 修补任意一个洞 | $O(\log k)$ |

> 原文该表右侧两列（语义 / 时间）在文字层中错位，上表按 operations 的语义与时间要求还原（†）。

---

## Problem 9. [20 points] Vapor Invite（Vapor 邀请）

Vapor 是一个有 $n$ 个 users 的 online gaming platform。每个 user 有 unique positive integer 的 ID $d_i$ 与一个可更新的 status，status 为 active 或 inactive。每天 Vapor 会在网上发布一个 active range（活跃区间）：一对正整数 $(a,b)$，其性质是「所有 ID $d_i$ 落在该区间内（即 $a \le d_i \le b$）的 user 都必须是 active 的」。Vapor 想发布一个包含尽可能多 active users 的 active range，并邀请他们参加特别的 tournament。

请描述一个 database，支持以下 worst-case operations：

| Operation | 语义 | 时间要求 |
|---|---|---|
| `build(D)` | 用 user ID $D = \{d_0,\ldots,d_{n-1}\}$ 初始化 database，所有 user 的 status 初值设为 active | $O(n\log n)$ |
| `toggle_status(d_i)` | 切换 ID 为 $d_i$ 的 user 的 status，例如从 active 变 inactive 或反之 | $O(\log n)$ |
| `big_active_range()` | 返回一个 active range $(a,b)$，使其包含的 active users 数量尽可能多 | $O(1)$ |

> 原文该表三行文字互相插入（`build` 的说明被 `toggle`、`big active range` 的行切开），上表按语义还原（†）。

---

## Scratch Paper（草稿页）

> SCRATCH PAPER 1 —— 3，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸写更长的解答，但务必在题目所在页写上「Continued on S1」（对应 S2、S3）。原文附 3 张同样格式的草稿页，此处合并记录一次，版面结构按原文保留 S1–S3。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
