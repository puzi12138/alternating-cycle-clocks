# Alternating rates maximize greedy occupancy on an even cycle

[简体中文](README.zh-CN.md)

This repository contains the proof that alternating fast and slow exponential clocks maximize the expected number of accepted vertices in the greedy independent-set process on an even cycle.

## Result

Let $`C_{2m}`$ have independent exponential clocks. Give exactly $`m`$ vertices rate $`\lambda>1`$ and the other $`m`$ vertices rate $`1`$. When its clock rings, a vertex is accepted if neither neighbor has already been accepted. For $`m\ge3`$, the two alternating assignments are the only maximizers, and one is a rotation of the other. Write $`D(a)`$ for the number of equal-rate edges, $`t=(\lambda-1)/(\lambda+1)`$, and $`a^*`$ for an alternating assignment. The proof gives

```math
\mathbb E K(a^*)-\mathbb E K(a)\ge\frac{9}{1600}D(a)t^2.
```

For $`C_4`$, every assignment accepts exactly two vertices. The theorem covers every $`\lambda>1`$, including rate ratios arbitrarily close to $`1`$ and arbitrarily large.

The main argument is mathematical. It expands the expectation into exact interval-removal probabilities, proves a uniform tail estimate, and checks a finite set of short-window inequalities with exact integer arithmetic. The finite checks are certificates for the displayed inequalities and are not simulations.

## Contents

- [English proof](proofs/alternating-cycle-clocks.md)
- [简体中文证明](proofs/alternating-cycle-clocks.zh-CN.md)
- [Long-interval estimate](proofs/cycle-clock-tail.md)
- [长区间估计](proofs/cycle-clock-tail.zh-CN.md)
- [Exact verification programs](code/cycle_clocks)

More topics and results are listed in the [mathematics research catalog](https://github.com/puzi12138/math-research).

## Verification

The programs use only the Python standard library.

```text
python code/cycle_clocks/verify_windows.py
python code/cycle_clocks/verify_small_cycles.py
python code/cycle_clocks/verify_cycle_tail.py
```

The source note records the finite state space, every exact certificate, and the literature boundary. The rearrangement theorem is presented as a result of this note, without a claim of priority over unsearched literature.
