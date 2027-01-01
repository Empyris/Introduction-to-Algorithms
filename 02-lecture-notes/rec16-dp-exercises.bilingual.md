<!-- ===== p1 ===== -->

# Recitation 16 · Dynamic Programming Exercises（动态规划习题）

> **来源注**：MIT 6.006 *Introduction to Algorithms*（Spring 2020），**Recitation 16**；Instructors: Erik Demaine, Jason Ku, and Justin Solomon。原件 4 页（第 4 页为 MIT OpenCourseWare 版权页）。页眉 `Recitation 16` 与页码不再重复。
>
> **原件缺陷记录（不替原文圆场）**
> 1. Edit Distance 的递推式第一行写 `x(i−1, j−1) if A(i) = B(i)`，两个下标都是 $i$ —— 应为 $A(i) = B(j)$。
> 2. Edit Distance 的参考代码第 2 行 `x = [[None] * len(A) for _ in range(len(B))]` **维度反了**：外层应是 `len(A)` 行、内层 `len(B)` 列，否则后面 `x[i][j]` 在 $i$ 接近 `len(A)` 时会越界（IndexError）。
> 3. 同段代码把 base case 写成 `x[0][0] = 0` 之后分别循环填 `x[i][0]`、`x[0][j]`，但 `range(1, len(A))` 与 `range(1, len(B))` 都从 1 开始，`x[len(A)-1][len(B)-1]` 的返回也不含第 0 行/列的完整边界 —— 递推本身没错，但边界长度少一格。译文保留原码并在此标注。

---

## [section] Exercise: Max Subarray Sum（最大子数组和）

给定含 $n$ 个整数的数组 $A$，问任意**非空** subarray（子数组）之和的最大值是多少？（在本课程中，subarray 一律指**连续**的一段元素。）

**例**：$A = [-9, 1, -5, 4, 3, -6, 7, 8, -2]$，最大子数组和为 $16$。

### [solution] Solution

我们可以用 brute force（暴力枚举）在 $O(n^3)$ 内解决：对 $O(n^2)$ 个 subarray 各花 $O(n)$ 时间求和。

**更快的做法**：注意到「和最大的 subarray」必定在某个位置**结束**。求**以位置 $k$ 结尾**的最大 subarray，可以花 $O(n)$ 时间：从 $k$ 向左扫描，维护一个 rolling sum（滚动和），沿途记下最大值。由于共有 $n$ 个可能的结束位置，这个算法是 $O(n^2)$ 时间。

**再快一步**：注意到每次向左扫描都在**重做**此前扫描已经做过的工作。让我们用 dynamic programming 把这份工作**复用**起来！

**1. Subproblems**

- $x(k)$：**以 $A[k]$ 结尾**的最大子数组和；
- 这是一个带条件的 prefix（前缀）subproblem，与 Longest Increasing Subsequence（最长递增子序列）类似；
- （练习：改用 suffixes 而不是 prefixes 重新表述。）

**2. Relate**

- 以 $k$ 结尾的最大子数组，要么用到第 $k-1$ 项，要么不用；
- 若不用，则该 subarray 就是 $A[k]$ 本身；
- 若用，则应当把「以 $k-1$ 结尾的最大子数组」整段接上；
- 于是

```math
x(k) = \max\{ A[k],\ A[k] + x(k-1) \}
```

**3. Topo. Order** —— subproblem $x(k)$ 只依赖严格更小的 $k$，因此无环。

**4. Base** —— $x(0) = A[0]$（因为 subarray 必须非空）。

**5. Original** ——

---

<!-- ===== p2 ===== -->

- 用递归 top down 或迭代 bottom up 求解；
- 原问题的解是所有 subproblem 的最大值，即 $\max\{ x(k) \mid k \in \{0, \dots, n-1\} \}$；
- subproblems 被用了**两次**：一次在算更大的下一项时，一次在最后取 max 时。

**6. Time**

- subproblem 个数：$O(n)$；
- 每个 subproblem 的工作量：$O(1)$；
- 求解原问题的时间：$O(n)$；
- 总计 $O(n)$ 时间。

```python
# bottom up implementation
def max_subarray_sum(A):
    x = [None for _ in A]              # memo
    x[0] = A[0]                        # base case
    for k in range(1, len(A)):         # iteration
        x[k] = max(A[k], A[k] + x[k - 1])  # relation
    return max(x)                      # original
```

---

## [section] Exercise: Edit Distance（编辑距离）

一个查重器需要检测两段文本 —— 字符串 $A$ 与字符串 $B$ —— 之间的相似度。一种相似度度量叫 **edit distance（编辑距离）**：把字符串 $A$ 变成字符串 $B$ 所需的**最少编辑次数**。一次 edit（编辑）可以是三种操作之一：删除 $A$ 中的一个字符、把 $A$ 中的一个字符替换成另一个字母、在 $A$ 的两个字符之间插入一个字符。

**要求**：描述一个 $O(|A||B|)$ 时间的算法，计算 $A$ 与 $B$ 之间的 edit distance。

### [solution] Solution

**1. Subproblems**

- 思路是不断修改 $A$，直到它的最后一个字符与 $B$ 匹配；
- $x(i, j)$：把「到 $A(i)$ 为止的前缀」变成「到 $B(j)$ 为止的前缀」所需的最少编辑次数；
- （练习：改用 suffixes 而不是 prefixes 重新表述。）

**2. Relate**

- 若 $A(i) = B(j)$，那就匹配上了！
- 否则需要编辑，使 $A$ 的最后一个元素等于 $B(j)$；
- 编辑要么是 insertion、replace、deletion（guess（猜）这一选择！）
- **Deletion** 删掉 $A(i)$；
- **Insertion** 把 $B(j)$ 加到 $A$ 末尾，然后再把它和 $B(j)$ 一起删掉；

---

<!-- ===== p3 ===== -->

- **Replace** 把 $A(i)$ 改成 $B(j)$，再把 $A(i)$ 与 $B(j)$ 一起去掉；

于是

```math
x(i, j) =
\begin{cases}
x(i-1,\ j-1) & A(i) = B(j)\\
1 + \min\left(x(i-1, j),\ x(i, j-1),\ x(i-1, j-1)\right) & \text{otherwise}
\end{cases}
```

> **原件笔误**：原文此处条件写作 $A(i) = B(i)$，两个下标都是 $i$；按上下文（与最后一个字符、即 $B(j)$ 比较）应为 $A(i) = B(j)$。

**3. Topo. Order** —— subproblem $x(i, j)$ 只依赖严格更小的 $i$ 与 $j$，因此无环。

**4. Base** —— $x(i, 0) = i$，$x(0, j) = j$（需要若干次插入或删除）。

**5. Original**

- 用递归 top down 或迭代 bottom up 求解；
- 原问题的解是 $x(|A|, |B|)$；
- （可存 parent pointers 以重建把 $A$ 变成 $B$ 的编辑序列。）

**6. Time**

- subproblem 个数：$O(n^2)$；
- 每个 subproblem 的工作量：$O(1)$；
- 运行时间：$O(n^2)$。

```python
def edit_distance(A, B):
    x = [[None] * len(A) for _ in range(len(B))]  # memo
    x[0][0] = 0                                   # base cases
    for i in range(1, len(A)):
        x[i][0] = x[i - 1][0] + 1                 # delete A[i]
    for j in range(1, len(B)):
        x[0][j] = x[0][j - 1] + 1                 # insert B[j] into A
    for i in range(1, len(A)):                    # dynamic program
        for j in range(1, len(B)):
            if A[i] == B[j]:
                x[i][j] = x[i - 1][j - 1]         # matched! no edit needed
            else:                                 # edit needed!
                ed_del = 1 + x[i - 1][j]          # delete A[i]
                ed_ins = 1 + x[i][j - 1]          # insert B[j] after A[i]
                ed_rep = 1 + x[i - 1][j - 1]      # replace A[i] with B[j]
                x[i][j] = min(ed_del, ed_ins, ed_rep)
    return x[len(A) - 1][len(B) - 1]
```

> **原件缺陷说明（照原码保留）**：第 2 行的 memo 维度写成 `[[None] * len(A) for _ in range(len(B))]`，即 $|B|$ 行 $|A|$ 列，与后面 `x[i][j]`（$i$ 遍历 $A$、$j$ 遍历 $B$）的用法相反，会越界；正确写法是 `[[None] * len(B) for _ in range(len(A))]`。

**Exercise**：修改上面的代码，使它返回把字符串 $A$ 变成字符串 $B$ 的一个**最短编辑序列**。（注意：上面代码里 base cases 之所以逐个单独计算，正是为了让重建解更容易。）
