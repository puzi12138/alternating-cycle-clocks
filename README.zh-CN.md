# 偶环上交替速率使贪心入选数最大

[English](README.md)

本仓库给出一个完整证明。偶环上的快慢指数时钟各占一半时，交替放置快钟和慢钟，使贪心独立集过程的期望入选顶点数最大。

## 结论

在 $`C_{2m}`$ 上放置相互独立的指数时钟。恰有 $`m`$ 个顶点的速率为 $`\lambda>1`$，其余顶点的速率为 $`1`$。时钟响起时，若该顶点的两个邻点都尚未入选，就接受该顶点。当 $`m\ge3`$ 时，仅有两种交替布置使期望入选数最大，二者互为旋转。记 $`D(a)`$ 为两端速率相同的边数，$`t=(\lambda-1)/(\lambda+1)`$，$`a^*`$ 为交替布置。证明给出

```math
\mathbb E K(a^*)-\mathbb E K(a)\ge\frac{9}{1600}D(a)t^2.
```

四点环的每种布置都恰好入选两个顶点。结论覆盖所有 $`\lambda>1`$，包括速率比接近 $`1`$ 和任意大的情形。

主论证是数学推导。它把期望展开为精确的区间端点删除概率，证明统一的长区间尾界，再用精确整数算术核验有限个短窗口不等式。有限检查是所列不等式的证书，不是模拟实验。

## 文件

- [English proof](proofs/alternating-cycle-clocks.md)
- [中文证明](proofs/alternating-cycle-clocks.zh-CN.md)
- [长区间估计](proofs/cycle-clock-tail.zh-CN.md)
- [Long-interval estimate](proofs/cycle-clock-tail.md)
- [精确核验程序](code/cycle_clocks)

更多课题与成果见[数学研究目录](https://github.com/puzi12138/math-research/blob/main/README.zh-CN.md)。

## 复核

程序只使用 Python 标准库。

```text
python code/cycle_clocks/verify_windows.py
python code/cycle_clocks/verify_small_cycles.py
python code/cycle_clocks/verify_cycle_tail.py
```

证明稿记录了有限状态空间、精确证书和查新边界。本文把重排定理作为本笔记的结果，不对未穷尽检索的文献优先权作主张。
