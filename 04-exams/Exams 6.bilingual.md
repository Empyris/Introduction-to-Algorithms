# 6.006 Solution: Quiz 1（第一次小测·解答）

> Introduction to Algorithms，Massachusetts Institute of Technology，Spring 2020
> Instructors: Erik Demaine, Jason Ku, and Justin Solomon

---

## 考试须知（Instructions）

- 在监考人明确允许之前，不要打开这本试题册。先读完整页的 instructions。
- quiz 开始后，请在这本试题册的每一页顶端写上你的名字。
- 你有 120 分钟，满分 120 分。不要在任何一题上停留太久。先浏览全部题目，再按最能推进的顺序动手。
- 允许携带一张双面 letter-sized 的手写笔记。不允许 calculators、cell phones 及其他 programmable 或 communication devices。
- 把解答写在预留空白处。答题页会被扫描、按题拆分后分别评分。空白不够时写「Continued on S1」（或 S2、S3），并在末尾对应的 scratch page 上续写。
- 不要把时间与纸张浪费在重新推导 lecture 或 recitation 里讲过的事实上，直接引用即可。
- 写 algorithm 时，清楚的英文描述就够，不要求 pseudo-code。但必须论证 correctness，并分析 asymptotic running time。即使没达到要求的 bound，correct 的低效解也有 partial credit。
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

> 原表行 7 的文字换行到两行，文字层顺序错乱；上表按语义还原（†）。

---

## Problem 1. [2 points] Information（信息填写，2 parts）

**（a）[1 point]** 在封面页写下你的名字与 email 地址。

> **Solution：** OK！

**（b）[1 point]** 在每一页顶端写下你的名字。

> **Solution：** OK！

---

## Problem 2. [8 points] Frequentest（出现最频繁者，2 parts）

下面两个 Python function 都能正确求解：给定含 $n$ 个正整数的 array $X$，$X$ 中最大整数为 $k$，返回 $X$ 中出现次数最多的整数。

假设：Python list 用 dynamic array 实现；Python dict 用 hash table 实现，且该 hash table 从 universal hash family 中随机选取 hash functions；`max(X)` 在 worst-case $O(|X|)$ 时间内返回 array $X$ 中的最大整数。对每个 function，用 $n$ 与 $k$ 表示它的 worst-case 与 expected running times。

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

i. Worst-case：

> **Solution：** $O(n^2)$

ii. Expected：

> **Solution：** $O(n)$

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

i. Worst-case：

> **Solution：** $O(n + k)$

ii. Expected：

> **Solution：** $O(n + k)$

**常见错误：** 说「一个 $O(1)$ 时间的 operation 做 $m$ 次，总共是 amortized $O(m)$ 时间」。（amortized 是对**同一数据结构上一串操作**的整体平均，不是把单次上界乘次数；而这里 hash table 的 worst-case 单次是 $O(n)$，不能当成 $O(1)$。）

---

## Problem 3. [10 points] Haphazard Heap（乱序堆，3 parts）

Array $[A, B, C, D, E, F, G, H, I, J]$ 表示一个含 10 个 items 的 binary min-heap，其中每个 item 的 key 是 distinct integer。请指出该 array 中哪些 item 的 key 可能是：

**（a）** 最小的整数

> **Solution：** $A$。（root 必为最小值。）

**（b）** 第三小的整数

> **Solution：** $B, C, D, E, F, G$。
>
> **常见错误：** 误以为第三小一定在 $B$ 或 $C$ 之中。

**（c）** 最大的整数

> **Solution：** $F, G, H, I, J$。
>
> **常见错误：** 以为最大整数一定在最底层（而不是「可以是任何 leaf」）。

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

（原 PDF 为矢量排版树：root 为 93；85、38 是 93 的孩子；23、63 是 85 的孩子；11、13 是 38 的孩子；17 是 23 的孩子。）

**（a）[6 points]** 假设上图所画的树是某个 binary max-heap $H$ 的 implicit tree。请给出 $H$ 的 array representation：先给出执行 operation `H.delete_max()` **之前**的，再给出**之后**的。

> **Solution：**
> - 之前：$[93, 85, 38, 23, 63, 11, 13, 17]$
> - 之后：$[85, 63, 38, 23, 17, 11, 13]$
>
> **常见错误：**
> - 堆没有建对（例如把 heap order 与 traversal order 搞混）；
> - 删除 max 的过程不正确（正确做法是先把 root 与最后一个 leaf 交换，再 heapify down）。

**（b）[4 points]** 改为假设上图原来的树是一棵 Sequence AVL Tree $S$（注意 Sequence data structures 是 zero-indexed 的）。$S$ 的叶子按 traversal order 依次存有 $(17, 63, 11, 13)$。对 $S$ 执行 operation `S.delete_at(3)`（含所有 rotations），然后按 traversal order 列出 operation 完成后 $S$ 叶子中存的 items。（不需要画树。）

> **Solution：** $(17, 85, 11, 13)$
>
> **常见错误：**
> - 用 heap order 而不是 traversal order 定 index（或用了 1-indexing）；
> - 列出完整的 traversal order（而不是只列 leaves）；
> - 删掉 item 后没有 rebalance 以满足 AVL Property。

---

## Problem 5. [20 points] Sorting Sock（分院袜，4 parts）

在 Wog Hearts School of Wizcraft and Witcherdry，$n$ 名新生由一件古老魔法器物 Sorting Sock 分入四个 house。Sorting Sock 先按四个学院各自的 attribute 把这 $n$ 名学生排序，再用排序结果做判定。对下面每一 part，指出并论证哪种 sort 最 efficient。（「efficient」的意思是：更快且 correct 的 algorithm 得分高于更慢的。）

**（a）[5 points]** 对 House Puffle Huff，学生必须按 friend number 排序，即他们在其他 $n - 1$ 名新生中有多少朋友；这个数值可以在 $O(1)$ 时间算出。

> **Solution：** friend number 是小于 $n$ 的非负整数，所以可以用 counting sort 在 worst-case $O(n)$ 时间内排序。（radix sort 也行，running time 相同。）由于每位学生的 friend number 都必须算一遍，任何 algorithm 至少要 $\Omega(n)$，所以这是 optimal 的。
>
> **常见错误：** 用了不是 $O(n)$ 的 sort。

**（b）[5 points]** 对 House Craven Law，学生必须按书本重量排序。书本重量无法精确测量，但 Sorting Sock 有一台 scale，可以在 $O(1)$ 时间内判定一堆书的总重量大于、小于还是等于另一堆书的总重量。

> **Solution：** 一次天平称重就是一次 comparison，结果是常数个 outcome，所以 comparison sort 的 $\Omega(n\log n)$ 下界适用。因此不可能比 worst-case $O(n\log n)$ 的 sorting algorithm 更好——用 merge sort，把 scale 当作比较两本书（两堆书）的工具即可。
>
> **常见错误：** 没有充分论证为什么 $O(n\log n)$ 是 optimal。

**（c）[5 points]** 对 House Driven Gore，学生必须按 bravery 排序。bravery 无法直接测量或量化，但对任意一群学生，Sorting Sock 可以在 $O(1)$ 时间内判定其中最勇敢的一个——例如给他们看一个很吓人的场景。

> **Solution：** 我们无法量化 bravery，所以别指望任何基于整数的 algorithm。但 Sorting Sock 可以在 $O(1)$ 时间内找出最勇敢的学生，于是反复从「所有尚未被选中的学生」里找出并选出最勇敢者，worst-case 共 $O(n)$ 时间，同样 optimal。（这就是 priority queue sort，把 Sorting Sock 当作找 maximum 的 priority queue。）
>
> **常见错误：** 论证 $\Omega(n\log n)$ 下界（这里根本拿不到 comparison 下界，因为每次查询是「找 max」而不是「比较两个」）。

**（d）[5 points]** 对 House Leather Skin，学生必须按 magical lineage 排序：一名学生在此前 $3\lceil\lg n\rceil + 4$ 代内的祖先中有多少位是 magical 的。请回想：人类无论会不会魔法，上一代总是有两位父母，不同于 binary tree node（至多一位 parent）。假设 Sorting Sock 可以在 $O(1)$ 时间内算出一名学生的 magical lineage。

> **Solution：** 每位学生在第 $k$ 代之前至多有 $2^k$ 位祖先。因此 wizard ancestors 的数目是一个非负整数，其上界为
>
> ```math
> \sum_{i=1}^{3\lceil\lg n\rceil+4} 2^i < 2^{3(\lceil\lg n\rceil+1)+5} = 2^8 \cdot n^3 = O(n^3)
> ```
>
> 于是可以用 radix sort 按 magical lineage 在 worst-case $O(n)$ 时间内排序，同样 optimal。
>
> **常见错误：**
> - 声称有 $3\lceil\lg n\rceil + 4$ 位祖先，而不是 $O(2^{3\lceil\lg n\rceil+4})$；
> - 说 $2^{3\lceil\lg n\rceil+4} = O(n)$ 并据此用 counting sort。

---

## Problem 6. [15 points] Triple Sum（三数之和）

给定三个 array $A, B, C$，各含 $n$ 个整数，给出一个 $O(n^2)$ 时间 algorithm 判定是否存在某个 $a \in A$、$b \in B$、$c \in C$ 使 $a + b + c = 0$。并说明 running time 属于 worst-case、expected 还是 amortized。

> **Solution：** 下面给出 expected 与 worst-case 两种解法（两种都按满分接受）。

### Expected Time（期望时间）

对每一对 $(a, b) \in A \times B$，把 $a + b$ 存入 hash table $H$。然后对每个 $c \in C$，若 $-c$ 出现在 $H$ 中则返回 Yes，否则返回 No。

**Correctness：** 若某个 $c \in C$ 的 $-c$ 出现在 $H$ 中，则 $-c = a_0 + b_0$（某 $(a_0,b_0) \in A \times B$），故 $a_0 + b_0 + c = 0$。反之，若不存在 $c \in C$ 使 $-c$ 等于某个 $a_0 + b_0$，则不存在解。

**Running Time：** $A \times B$ 中共 $O(n^2)$ 对，插入 $H$ 需 expected $O(n^2)$。随后对每个 $-c$ 查 $H$ 各需 expected $O(1)$，共 expected $O(n)$。故总时间 expected $O(n^2)$。

### Worst-case Solution（最坏情况时间，原文续写在 S1）

把 $A$ 与 $B$ 用 merge sort 递增排序。我们给出一个 two-finger algorithm（双指针算法）判定是否存在 $a \in A$ 与 $b \in B$ 之和等于给定的 $-c$。对每个 $c \in C$ 都做一次，就直接判定了 $a+b+c=0$。

初始令 $i = 0$ 指向 $A$，$j = n - 1$ 指向 $B$，重复以下过程，直到 $i = n$ 或 $j = -1$：

- 若 $A[i] + B[j] > -c$，则 $i$ 加一；
- 若 $A[i] + B[j] < -c$，则 $j$ 减一；
- 否则 $A[i] + B[j] = -c$，返回 Yes。

若过程结束时仍未返回 Yes，则返回 No。

**Correctness：** 先证明一个 claim：循环保持 invariant——在每一轮开始时，对任意 $0 \le i_0 < i$ 与任意 $n - 1 \ge j_0 > j$，都没有 $A[i_0] + B[j_0] = -c$。对 $k = i - j$ 作 induction（归纳）。当 $k = i - j = -n + 1$ 时该 invariant 显然成立。假设对所有 $k' < k = i - j$ 成立。若当前轮的 $i = i'$、$j = j'$，由于算法尚未返回，上一轮开始时只有两种情形：

- Case 1，$(i', j') = (i' - 1,\ j')$：此时 $i' - 1 - j' = k - 1 < k$，由归纳假设，对任意 $i_0 < i' - 1$ 或 $j_0 > j'$ 都没有 $A[i_0] + B[j_0] = -c$。而 $i$ 之所以增加，是因为 $A[i' - 1] + B[j'] > -c$；又 $B[j'] \le B[j_0]$ 对所有 $j_0 > j'$ 成立，故 $A[i' - 1] + B[j_0] > -c$ 对所有 $j_0 > j'$ 成立，invariant 得以恢复。
- Case 2，$(i', j') = (i',\ j' + 1)$：此时 $i' - (j' + 1) = k - 1 < k$，由归纳假设，对任意 $i_0 < i'$ 或 $j_0 > j' + 1$ 都没有 $A[i_0] + B[j_0] = -c$。而 $j$ 之所以减少，是因为 $A[i'] + B[j' + 1] < -c$；又 $A[i'] \ge A[i_0]$ 对所有 $i_0 < i'$ 成立，故 $A[i_0] + B[j' + 1] < -c$ 对所有 $i_0 < i'$ 成立，invariant 得以恢复。

故 claim 成立。于是若算法未返回 Yes 就终止，则必有 $i = n$ 或 $j = -1$，claim 说明 $A$ 中（相应地 $B$ 中）没有任何整数能与 $c$ 组成零和三元组。

**Running Time：** 排序 $A$ 与 $B$ 用 worst-case $O(n\log n)$。two-finger algorithm 要跑 $n$ 次；单次 worst-case $O(n)$：每轮 $O(1)$ 工作，且要么 $i$ 增加要么 $j$ 减少，循环在 $i = n$ 或 $j = -1$ 时终止，故至多执行 $2n = O(n)$ 轮。总时间 worst-case $O(n^2)$。

**常见错误：**

- 用 counting / radix sort 或建 direct access array（$u$ 无界，故不 efficient）；
- 说「$n$ 次 hash table 插入给出 amortized bound」；
- 枚举所有三元组，$O(n^3)$。

---

## Problem 7. [15 points] Where Am i?（我在哪？）

给定含 $n$ 个节点的 Sequence AVL Tree $T$，以及指向 $T$ 中节点 $v$ 的 pointer，描述一个 $O(\log n)$ 时间 algorithm 返回节点 $v$ 在 $T$ 的 traversal order 中的 index $i$（zero-indexed）。

（回想：$T$ 中每个节点 $u$ 存有 `u.item`、`u.parent`、`u.left`、`u.right`、`u.height`、`u.size`。）

> **Solution：** 算法是：从 $v$ 一路向上走到 Sequence AVL Tree 的 root $r$，沿途累计 traversal order 中排在 $v$ 之前的 node 数；因为排在 $v$ 之前的 node 数就等于 $v$ 的（zero-indexed）index。
>
> 令 $\#_v(u)$ 表示在顶点 $u$ 的 subtree 中、排在 $v$ 之前的顶点数（$v$ 在 $u$ 的 subtree 内）。则当 $v$ 有左孩子时 $\#_v(v) = v.\mathrm{left}.\mathrm{size}$，否则为 0，可在 $O(1)$ 时间算出。然后从 $v$ 开始对每个祖先 $u$，由 $\#_v(u)$ 算出 $\#_v(u.\mathrm{parent})$。有两种情形：
>
> - **Case 1，$u$ 是 $u.\mathrm{parent}$ 的左孩子：** 此时在 $u.\mathrm{parent}$ 的 subtree 中排在 $v$ 之前的所有 node 都在 $u$ 的 subtree 内，故 $\#_v(u.\mathrm{parent}) = \#_v(u)$。
> - **Case 2，$u$ 是 $u.\mathrm{parent}$ 的右孩子：** 此时 $u.\mathrm{parent}$ 左 subtree 的所有 node 都排在 $v$ 之前（$u$ 本身也是），故 $\#_v(u.\mathrm{parent}) = 1 + u.\mathrm{parent}.\mathrm{left}.\mathrm{size} + \#_v(u)$。
>
> 最后返回 $\#_v(r)$，它就是 $r$ 的 subtree（即整棵树）中排在 $v$ 之前的 node 数。Correctness 已在算法描述中论证。该 algorithm 对 $v$ 的每个祖先花 worst-case $O(1)$，而 Sequence AVL Tree 是 balanced 的，祖先数由 $O(\log n)$ 界定，故 worst-case $O(\log n)$。
>
> **常见错误：**
> - 做成了「给定 $i$ 求 $v$」，方向反了；
> - 提前中断（例如发现当前 node 是左孩子就停，而不继续向上走）；
> - 从 root 向下走（假定知道该往哪走才能找到 $v$）。

---

## Problem 8. [20 points] Methane Menace（甲烷威胁）

FearBird 是一名 supervillain，一直在 mahtoG City 的 methane gas pipe network 上打出小洞。该网络由 $n$ 根 pipe 组成，每根 pipe 有一个 distinct positive integer 的 label。洞 $i$ 由一对正整数 $(p_i, d_i)$ 指定：$p_i$ 是打洞的 pipe label，$d_i$ 是该洞到 pipe $p_i$ 前端的距离。假设同一根 pipe $p_i$ 上任意两个洞到前端的距离都不同。发现新洞 $(p_i, d_i)$ 时，城市会收到一条 report 并记录下来。

城市按以下 priority scheme 定期 patch 洞：

- 若每根 pipe 至多有一个洞，则任选一个（存在的）洞修补；
- 否则，在同一根 pipe 上出现的洞对 $(p_i, d_i)$ 与 $(p_j, d_j)$（即 $p_i = p_j$）中，找出距离 $|d_i - d_j|$ 最小的一对，并修补其中之一。

描述一个 database 支持以下 operations，其中 $k$ 是 operation 发生时已记录但未修补的洞数。并说明 running time 属于 worst-case、expected 还是 amortized。

| Operation | 语义 | 时间要求 |
|---|---|---|
| `initialize(H)` | 用 $n$ 个洞 $H = \{(p_0,d_0),\ldots,(p_{n-1},d_{n-1})\}$ 初始化 database，每根 pipe 上恰有一个洞 | $O(n)$ |
| `report(p_i, d_i)` | 记录 pipe $p_i$ 上距离 $d_i$ 处存在一个洞 | $O(\log k)$ |
| `patch()` | 按上述 priority scheme 修补任意一个洞 | $O(\log k)$ |

> 原表两列错位，上表按语义还原（†）。

> **Solution：** 为实现这个 database，维护以下 data structures：
>
> - 每根 pipe $p$ 一棵 Set AVL tree $T_p$，存 $p$ 上所有未修补的洞，以洞距为 key；
> - 一个 Hash Table $D$，把每根 pipe $p$ 映射到它的树 $T_p$；
> - 一个 Binary Min Heap $Q$，存同一根 pipe $p$ 上每一对相邻的洞 $(p, d_1, d_2)$，key 取距离 $|d_2 - d_1|$；以及每个 lonely hole（孤洞，即该 pipe 上只有它一个洞）$(p, d)$，key 取 $\infty$（当多个存储项 key 相同时，把它们放进一个以 $(p, d_1, d_2)$ 或 $(p, d)$ 为 key 的 Hash Table）；
> - 一个 Hash Table $C$，把每个相邻洞对 $(p, d_1, d_2)$ 或孤洞 $(p, d)$ 映射到它在 $Q$ 中的位置。

关于这个解法的一些补充说明：

- $C$ 或 $Q$ 都可以换成 Set AVL Tree，界完全相同。
- 本题原意**不要求** augmentation，所以本解法没有用它。但也可以用：
  - 例如把 $C$ 与 $Q$ 合并成一棵 Set AVL Tree，key 与 $C$ 相同，每个 node 存指向 subtree 内最小距离的 pointer；
  - 例如在每棵 $T_p$ 上维护该 pipe 内的最小距离（要高效维护这个 augmentation，要么维护每个洞到其 successor / predecessor 的距离——那不是 subtree property——要么按 subtree 内 min / max 距离来 augment 才正确）。

### 各 operation 的实现（原文续写在 S2）

**`initialize(H)`：** 初始化空的 $D$ 与 $C$；对每个 $(p,d) \in H$，建一棵空的 Set AVL Tree $T_p$，把 $d$ 插入 $T_p$，再把 $p$ 以映射到 $T_p$ 的形式插入 $D$。然后对每个 $(p,d) \in H$ 以 $\infty$ 为 key 存入 $Q$ 的 hash table，再把 $(p,d)$ 插入 $C$ 并映射到它在 $Q$ 中的位置。建 $D$ 用 expected $O(n)$；每个 $(p,d)$ 的处理是 $O(1)$（插入 $D$ 时是 expected）。故总共 expected $O(n)$，且直接维持 database 的 invariants。（注意 $D$ 不能用 Set AVL Tree，构造它可能花 $\Theta(n\log n)$。）

**`report(p, d)`：** 在 $D$ 中 lookup $p$ 找到 $T_p$，然后把 $d$ 插入 $T_p$。

- 若 $d$ 在 $T_p$ 中既无 predecessor 也无 successor，则把 $(p,d)$ 以 key $\infty$ 插入 $Q$，并把它插入 $C$ 映射到 $Q$ 中的位置。
- 否则 $d$ 在 $T_p$ 中有 predecessor 或 successor：
  - 若 $d$ 同时有 predecessor $d_1$ 与 successor $d_2$，在 $C$ 中 lookup $(p, d_1, d_2)$ 找到它在 $Q$ 中的位置，然后把它从 $C$ 和 $Q$ 中删掉；
  - 否则只有一个，记作 $d_0$，在 $C$ 中 lookup $(p, d_0)$ 找到它在 $Q$ 中的位置，然后把它从 $C$ 和 $Q$ 中删掉；
  - 两种情形之后：若 $d$ 有 predecessor $d_1$，则以 key $|d - d_1|$ 把 $(p, d_1, d)$ 加入 $Q$，并加入 $C$ 指向它在 $Q$ 中的位置；
  - 若 $d$ 有 successor $d_2$，则以 key $|d_2 - d|$ 把 $(p, d, d_2)$ 加入 $Q$，并加入 $C$ 指向它在 $Q$ 中的位置。

该过程只做常数次 worst-case $O(\log k)$ 或 amortized expected $O(1)$ 的 operations，故该 operation 为 amortized expected $O(\log k)$；它把不再相邻 / 不再孤立的项删掉、把新产生的相邻对或孤洞加入，从而维持 invariants。

**`patch()`：** 从 $Q$ 中删掉最小项——它是 pipe $p$ 上含一个或两个洞的项；把它从 $C$ 中删掉；在 $D$ 中 lookup $p$ 找到 $T_p$；再把相关的洞从 $T_p$ 中删掉。该过程只做常数次 worst-case $O(\log k)$ 或 amortized expected $O(1)$ 的 operations，故为 amortized expected $O(\log k)$，并直接维持 invariants。它之所以 correct，是因为 $Q$ 恰好实现了要求的 priority scheme：key 更小的相邻对优先；只有当 $Q$ 中不存在 key 有限的相邻对时，才会去删一个孤洞。

**常见错误：** 见 S3 草稿页（下文）。

---

## Problem 9. [20 points] Vapor Invite（Vapor 邀请）

Vapor 是一个有 $n$ 个 users 的 online gaming platform。每个 user 有 unique positive integer 的 ID $d_i$ 与可更新的 status，status 为 active 或 inactive。每天 Vapor 会在网上发布一个 active range：一对正整数 $(a,b)$，其性质是「所有 ID $d_i$ 落在该区间内（即 $a \le d_i \le b$）的 user 都必须是 active 的」。Vapor 想发布一个包含尽可能多 active users 的 active range，并邀请他们参加特别的 tournament。

描述一个 database 支持以下 worst-case operations：

| Operation | 语义 | 时间要求 |
|---|---|---|
| `build(D)` | 用 user ID $D = \{d_0,\ldots,d_{n-1}\}$ 初始化 database，所有 user 的 status 初值设为 active | $O(n\log n)$ |
| `toggle_status(d_i)` | 切换 ID 为 $d_i$ 的 user 的 status（active ↔ inactive） | $O(\log n)$ |
| `big_active_range()` | 返回一个 active range $(a,b)$，使其包含的 active users 数量尽可能多 | $O(1)$ |

> 原表三行文字互相插入，上表按语义还原（†）。

> **Solution：** 维护一棵 Set AVL Tree $T$，存每个 user ID 及其 status，以 ID 为 key。另外把 $T$ 中每个 node $x$ 用四个 subtree properties 做 augmentation：
>
> - $x.\mathrm{size}$：subtree 中 ID 的个数（课上讲过）。
> - $x.\mathrm{suffix} = (d, m)$：subtree 中最小的 ID $d$，使得 subtree 中从 $d$ 起的 $m$ 个 ID $d' \ge d$ 全部 active；若不存在则为 None。可在 $O(1)$ 时间算出：取右 subtree 的 suffix $(d_R, m_R)$；若 $m_R$ 等于右 subtree 的大小且 $x$ 是 active，则返回左 subtree 的 suffix $(d_L, m_L)$ 但把 $m_L$ 加上 $m_R + 1$（若左 suffix 为 None，则返回 $(x.\mathrm{key},\ m_R + 1)$）。
> - $x.\mathrm{prefix} = (d, m)$：subtree 中最大的 ID $d$，使得 subtree 中从 $d$ 起的 $m$ 个 ID $d' \le d$ 全部 active；若不存在则为 None。可在 $O(1)$ 时间算出：取左 subtree 的 prefix $(d_L, m_L)$；若 $m_L$ 等于左 subtree 的大小且 $x$ 是 active，则返回右 subtree 的 prefix $(d_R, m_R)$ 但把 $m_R$ 加上 $m_L + 1$（若右 prefix 为 None，则返回 $(x.\mathrm{key},\ m_L + 1)$）。
> - $x.\mathrm{substring} = (a, b, m)$：$a, b$ 是 subtree 中的 ID，使得 subtree 中所有满足 $a \le d \le b$ 的 $m$ 个 ID 全部 active，且 $m$ 最大。可在 $O(1)$ 时间算出：取左、右 subtree 的 substring $(a_L, b_L, m_L)$ 与 $(a_R, b_R, m_R)$，若 $x$ 是 active，再取左 subtree 的 suffix $(d_L, m_L')$ 与右 subtree 的 prefix $(d_R, m_R')$；然后比较 $(m_L,\ m_L' + 1 + m_R',\ m_R)$ 三者，相应返回 $(a_L, b_L, m_L)$、$(d_L, d_R, m_L' + 1 + m_R')$ 或 $(a_R, b_R, m_R)$。
>
> **`build(D)`：** 在 worst-case $O(n\log n)$ 时间内建出 Set AVL Tree $T$，每次 insertion 时维护上述自定义 augmentations。
>
> **`toggle_status(d_i)`：** 在 worst-case $O(\log n)$ 内把 $d_i$ 从 $T$ 中删掉，在 $O(1)$ 内切换其 status，再在 worst-case $O(\log n)$ 内把 $d_i$ 插回 $T$（同样维护 augmentations）。
>
> **`big_active_range()`：** 直接返回 root 处的 substring augmentation，worst-case $O(1)$；按我们 augmentation 的定义它是 correct 的。

---

## Scratch Paper（草稿页）与常见错误汇总

> SCRATCH PAPER 1 —— 3，DO NOT REMOVE FROM THE EXAM（不得从试卷中撕下）。

若答题空白不够，可用草稿纸续写，但务必在题目所在页写上「Continued on S1」（对应 S2、S3）。原文附 3 张草稿页，其中 S1 续写了 Problem 6 的 worst-case 解，S2 续写了 Problem 8 的各 operation 实现，S3 汇总了常见错误。上述内容已并入对应题目小节，此处保留版面结构。

**常见错误（Problem 8）：**

- 在某根 pipe 内取 minimum，而不是在**所有** pipes 上取 minimum；
- 没有让「有多个洞的 pipe」优先于「只有一个洞的 pipe」；
- 在所有 pipes 上存一棵 AVL 或 heap，但无法在时限内维护；
- 试图用 augmentation 解但做错了；
- 声称往 sorted array 插入是 $O(\log n)$；
- 初始化一个大小非多项式界的 direct access array；
- 用 Sequence AVL Tree 而不是 Set AVL Tree。

**常见错误（Problem 9）：**

- 假设最大区间一定穿过 root；
- 声称有 substring augmentation，却没说明如何在 $O(1)$ 内维护它；
- 用两棵 AVL Tree，一棵存 active、一棵存 inactive（这对找最大区间没有帮助）；
- 维护 substring augmentation 时没有考虑「跨 root 的 substring」。

---

> 来源：MIT OpenCourseWare，6.006 Introduction to Algorithms，Spring 2020。引用与使用条款见 https://ocw.mit.edu/terms
