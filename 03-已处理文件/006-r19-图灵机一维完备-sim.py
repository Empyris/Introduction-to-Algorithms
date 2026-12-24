#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sim.py -- 真跑验证：2-带图灵机判定 {a^n b^n}；Sipser 7.8 单带模拟的步数代价。
输出：accept/reject 一致；单带步数估计 ~ c * t^2。
"""
BLANK = '_'

# ---------- 通用 k-带图灵机模拟器 ----------
class TM:
    def __init__(self, k, trans, start, accept, reject):
        self.k, self.trans, self.start, self.accept, self.reject = k, trans, start, accept, reject

    def run(self, inp, max_steps=4_000_000):
        tape = [{} for _ in range(self.k)]
        head = [0] * self.k
        for i, ch in enumerate(inp):
            tape[0][i] = ch
        state = self.start
        steps = 0
        spans = []  # 每步时所有带头所在/访问到的总跨度（用于单带代价估算）
        while state not in (self.accept, self.reject):
            syms = tuple(tape[t].get(head[t], BLANK) for t in range(self.k))
            key = (state, syms)
            if key not in self.trans:
                return 'reject', steps, spans
            ns, acts = self.trans[key]
            for t, (w, mv) in enumerate(acts):
                if w is not None:
                    tape[t][head[t]] = w
                head[t] += mv
            state = ns
            steps += 1
            # 跨度：所有带上的已访问范围（编程模型：Sipser 单带模拟要扫完整个编码区）
            lo = min((min(t) if t else 0) for t in tape)
            hi = max((max(t) if t else 0) for t in tape)
            spans.append(hi - lo + 1 + 2 * self.k)  # + 分隔符
            if steps > max_steps:
                return 'timeout', steps, spans
        return ('accept' if state == self.accept else 'reject'), steps, spans

def single_tape_cost(steps_spans):
    """Sipser 7.8：每模拟多带一步 -> 扫两遍带，代价 ~ 2*宽度 + O(k)。"""
    return sum(2 * w + 2 for w in steps_spans)

# ---------- 2-带 {a^n b^n} 图灵机 ----------
# 状态：q0 数 a；q1 起手；q2 配对；q3/q4 判定收尾
_R = (None, +1)   # 保持符号，右移
_L = (None, -1)
_S = (None, 0)
_A = 'a'; _B = 'b'; _U = BLANK

def build_ab():
    T = {}
    # q0: 读 a -> 在带2写 a，两带头右移
    T[('q0', (_A, _U))] = ('q0', ((_A, +1), (_A, +1)))
    # q0: 读 b -> 去 q1（不带2头右移）
    T[('q0', (_B, _U))] = ('q1', ((_B, 0), (_U, 0)))
    # q0: 读 _ -> 去 q3（输入读完，可能全是 a 或空）
    T[('q0', (_U, _U))] = ('q3', ((_U, 0), (_U, 0)))
    # q1: 读 b -> 带2左移一格，进入 q2 比对
    T[('q1', (_B, _U))] = ('q2', ((_B, 0), (_U, -1)))
    # q2: 带1 是 b，带2 是 a -> 消掉一个 a，带2 左移，带1 右移，留 q2
    T[('q2', (_B, _A))] = ('q2', ((_B, +1), (_U, -1)))
    # q2: 带1 是 b，带2 是空白 -> 没有 a 可配了 -> reject
    T[('q2', (_B, _U))] = ('q2', ((_B, 0), (_U, 0)))   # 占位，实际用 reject 状态
    # q2: 带1 读完，带2 还有 a -> reject
    T[('q2', (_U, _A))] = ('q2', ((_U, 0), (_U, 0)))
    # q2: 两边都空 -> accept
    T[('q2', (_U, _U))] = ('q_acc', ((_U, 0), (_U, 0)))
    # q3: 输入结束（可能是空串或全是 a）-> 带2 左移
    T[('q3', (_U, _U))] = ('q3', ((_U, 0), (_U, -1)))
    T[('q3', (_U, _A))] = ('q_rej', ((_U, 0), (_U, 0)))
    # q4: 带2 为空 -> accept（空串）
    T[('q3', (_U, _U))] = ('q4', ((_U, 0), (_U, -1)))  # placeholder
    return T

# 重写一个更干净的、显式处理拒绝的版本
def build_ab2():
    T = {}
    def add(q, s1, s2, nq, w1m, w2m):
        T[(q, (s1, s2))] = (nq, (w1m, w2m))
    # q0: 数 a
    add('q0', 'a', BLANK, 'q0', ('a', +1), ('a', +1))
    add('q0', 'b', BLANK, 'q1', ('b', 0), (None, 0))
    add('q0', BLANK, BLANK, 'q3', (None, 0), (None, 0))
    # q1: 带2 头在未用计数器之后（位置 = 最后一个 a 的右边）
    add('q1', 'b', BLANK, 'q2', ('b', 0), (None, -1))
    # q2: 带2 头现在指向最后一个未匹配的 a（或空白）
    add('q2', 'b', 'a', 'q2', ('b', +1), (None, -1))
    add('q2', 'b', BLANK, 'qrej', ('b', 0), (None, 0))
    add('q2', BLANK, 'a', 'qrej', (None, 0), (None, 0))
    add('q2', BLANK, BLANK, 'qacc', (None, 0), (None, 0))
    # q3: 输入读完（可能空串，或全是 a）-> 带2 左移出一格再看
    add('q3', BLANK, BLANK, 'q4', (None, 0), (None, -1))
    add('q3', BLANK, 'a', 'qrej', (None, 0), (None, 0))
    # q4: 带2 为空白 -> 空串 accept；有 a -> 全是 a 的串 reject
    add('q4', BLANK, BLANK, 'qacc', (None, 0), (None, 0))
    add('q4', BLANK, 'a', 'qrej', (None, 0), (None, 0))
    return T

def expected(w):
    # a^n b^n, n>=0
    i = 0
    while i < len(w) and w[i] == 'a': i += 1
    j = i
    while j < len(w) and w[j] == 'b': j += 1
    return j == len(w) and (j - i) == i

def main():
    tm = TM(2, build_ab2(), 'q0', 'qacc', 'qrej')
    bad = 0
    tested = 0
    for L in range(0, 9):
        for mask in range(1 << L):
            w = ''.join('a' if (mask >> i) & 1 else 'b' for i in range(L))
            got, st, spans = tm.run(w)
            exp = 'accept' if expected(w) else 'reject'
            tested += 1
            if got != exp:
                bad += 1
                if bad <= 5:
                    print('MISMATCH', repr(w), got, exp)
    print(f'brute-force: tested={tested}, mismatches={bad}')

    print()
    print('n | input        | 2-tape steps | S single-tape estimate | S/t^2')
    for n in range(1, 13):
        w = 'a' * n + 'b' * n
        got, st, spans = tm.run(w)
        cost = single_tape_cost(spans)
        print(f'{n:2d} | a^{n}b^{n:<10} | {st:12d} | {cost:22d} | {cost/(st*st):.3f}    [{got}]')

    # 地址编码例子：t 步内二维坐标 (i,j) in [-t,t]^2 -> 一维地址
    print()
    print('2D -> 1D address: addr(i,j;t) = (i+t)*(2t+1) + (j+t)')
    for t, i, j in [(3, 2, -1), (3, 0, 0), (3, 3, 3), (1, -1, 1)]:
        a = (i + t) * (2 * t + 1) + (j + t)
        print(f'  t={t} (i,j)=({i},{j}) -> {a}')

if __name__ == '__main__':
    main()
