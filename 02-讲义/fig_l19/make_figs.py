# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle
import numpy as np

for f in [r'C:/Windows/Fonts/msyh.ttc', r'C:/Windows/Fonts/simhei.ttf']:
    fm.fontManager.addfont(f)
plt.rcParams['font.family'] = 'Microsoft YaHei'
plt.rcParams['mathtext.fontset'] = 'dejavusans'
plt.rcParams['axes.unicode_minus'] = False

GREEN = '#1e8449'
BLUE = '#2471a3'
LBLUE = '#2980b9'
YEL = '#b7950b'
RED = '#c0392b'
GREY = '#7f8c8d'


def draw_left(ax, n0=None):
    ax.set_xlim(0, 10)
    ax.set_ylim(-2.5, 10)
    ax.axis('off')
    ax.add_patch(Rectangle((0.25, 0.25), 9.5, 9.5, fc='#fdf2f2', ec=RED, lw=2.2, ls='--'))
    ax.text(5, 9.35, '全体判定问题（多数不可判定）', ha='center', va='top',
            fontsize=13, color=RED, weight='bold')
    ax.add_patch(Rectangle((0.8, 0.8), 8.4, 8.0, fc='#eaf2f8', ec=BLUE, lw=2))
    ax.text(5, 8.45, 'R（有限时间可判定 / recursive languages）', ha='center',
            fontsize=12, color=BLUE, weight='bold')
    ax.add_patch(Rectangle((1.6, 1.5), 6.8, 6.3, fc='#d6eaf8', ec=LBLUE, lw=2))
    ax.text(5, 7.50, r'EXP（$2^{n^{O(1)}}$）', ha='center', fontsize=13,
            color='#154360', weight='bold')
    ax.add_patch(Rectangle((2.6, 2.4), 3.9, 3.9, fc='#fef9e7', ec=YEL, lw=2, ls='--'))
    ax.text(4.55, 6.05, 'NP', ha='center', fontsize=14, color=YEL, weight='bold')
    ax.add_patch(Rectangle((3.2, 3.0), 2.6, 2.6, fc='#eafaf1', ec=GREEN, lw=2))
    ax.text(4.5, 4.75, r'P（$n^{O(1)}$）', ha='center', fontsize=13, color=GREEN, weight='bold')
    ax.text(5, -0.55, r'$P \subseteq NP \subseteq EXP \subsetneq R \subseteq$ 全体',
            ha='center', fontsize=12, color='#333')
    ax.text(5, -1.15, r'$P \subsetneq EXP \subsetneq R$ 已证；$P$ vs $NP$ 未解',
            ha='center', fontsize=10, color=GREY)
    ax.text(5, -1.75, 'P 与 NP 之间的虚线 = 未证', ha='center', fontsize=9, color=GREY)
    if n0 is not None:
        p3 = n0 ** 3
        e2 = 2.0 ** n0
        ok3 = p3 <= 1e9
        ok2 = e2 <= 1e9
        ax.text(5, -2.35,
                'n=%d：n^3=%.3g（%s），2^n=%.3g（%s）'
                % (n0, p3, '秒内' if ok3 else '超秒级', e2, '秒内' if ok2 else '远超秒级'),
                ha='center', fontsize=10, color=(GREEN if (ok3 and ok2) else RED))


def draw_right(ax, n0=None):
    ns = np.arange(1, 61)
    ax.set_xlim(1, 60)
    ax.set_ylim(1e0, 1e19)
    ax.set_yscale('log')
    ax.plot(ns, ns ** 3, color=GREEN, lw=2.4, label=r'多项式 $n^3$（P 侧）')
    ax.plot(ns, 2.0 ** ns, color=BLUE, lw=2.4, label=r'指数 $2^n$（EXP 侧）')
    ax.axhline(1e9, color=GREY, ls=':', lw=1.2)
    ax.text(1.5, 1.5e9, r'1 秒 @ $10^9$ 步/秒', fontsize=10, color=GREY)
    ax.axhline(3.15e16, color=RED, ls=':', lw=1.2)
    ax.text(1.5, 6.0e16, r'1 年 @ $10^9$ 步/秒（$3.15\times10^{16}$）', fontsize=10, color=RED)
    ax.set_xlabel('输入规模 n', fontsize=12)
    ax.set_ylabel('基本操作数（log 轴）', fontsize=12)
    ax.set_title(r'参数视角：$n^3$ 与 $2^n$ 在 n≈10 交叉', fontsize=13)
    ax.grid(alpha=0.3, which='major')
    ax.legend(fontsize=10, loc='lower right')
    ax.annotate('交叉 n≈10', xy=(10, 1000), xytext=(15, 40),
                fontsize=10, color='#333',
                arrowprops=dict(arrowstyle='->', color='#333', lw=1.1))
    if n0 is not None:
        ax.axvline(n0, color=RED, lw=1.6, alpha=0.85)
        ax.scatter([n0], [n0 ** 3], color=GREEN, zorder=5, s=45)
        ax.scatter([n0], [2.0 ** n0], color=BLUE, zorder=5, s=45)


def render(n0, path=None, figsize=(16, 7.6), dpi=100, suptitle=True, footer=True):
    fig = plt.figure(figsize=figsize, dpi=dpi)
    ax1 = fig.add_axes([0.02, 0.08, 0.44, 0.84])
    ax2 = fig.add_axes([0.54, 0.12, 0.43, 0.78])
    draw_left(ax1, n0)
    draw_right(ax2, n0)
    if suptitle:
        fig.suptitle('复杂度类谱系（对象视角）+ 预算何时翻车（参数视角）', fontsize=15, y=0.985)
    if footer:
        fig.text(0.5, 0.015,
                 '左：P/NP/EXP/R 包含关系，虚线=未证。右：n=20 时 2^20≈1.05e6 步、20^3=8000 步；'
                 'n=50 时 2^50≈1.13e15 步（越过 1 年预算的 1/28），而 50^3=1.25e5 步。',
                 ha='center', fontsize=11, color='#333')
    if path:
        fig.savefig(path, dpi=dpi, facecolor='white')
        plt.close(fig)
        return None
    return fig


if __name__ == '__main__':
    render(20, 'fig1_static.png')
    print('ok')
