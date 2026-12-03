# Alternating rates maximize greedy occupancy on an even cycle

**English** · [简体中文](alternating-cycle-clocks.zh-CN.md)

## Theorem

Let $n=2m\ge4$. The vertices of $C_n$ have independent exponential clocks. Exactly $m$ have rate $\lambda>1$ and the other $m$ have rate $1$. Each clock rings once. Its vertex is accepted if no neighbor has already been accepted. For a rate assignment $a$, let $K(a)$ count the accepted vertices and let $D(a)$ count the edges whose endpoints have equal rates. Write $a^*$ for an alternating assignment and set $t=(\lambda-1)/(\lambda+1)$.

**For $m\ge3$,**

**(1)**

```math
\mathbb E K(a^*)-\mathbb E K(a)
\ge \frac{9}{1600}\,D(a)t^2.
```

The two alternating assignments are therefore the only maximizers on a labeled cycle. For $m=2$, the first arrival is accepted and blocks its two neighbors. Its opposite vertex is then also accepted, so every assignment yields exactly two accepted vertices. At $\lambda=1$ all assignments have the same expectation.

The proof uses a finite integer certificate for short intervals, a uniform bound for all longer intervals, and a separate exact check for four small cycles. The constant $9/1600$ is the difference between the two estimates used for $n\ge14$.

## 1. Local minima and the number accepted

Fix distinct arrival times. Call a vertex a valley if it arrives before both neighbors. Every valley is accepted. Along the arc between consecutive valleys, arrival times strictly increase and then strictly decrease. Starting at either valley and moving toward the peak, vertices alternate between accepted and blocked up to the peak, since each such vertex has exactly one earlier neighbor. The peak has two earlier neighbors.

If the arc has even length, the distances from its two valleys to the peak have the same parity. The peak is accepted when both distances are even and is blocked from both sides when they are odd. In either case, consecutive accepted vertices on the arc are two edges apart. If the arc has odd length, the peak is blocked from just one side and there is exactly one gap of three edges. A single valley yields one arc of even length around the entire cycle. Since the gaps between accepted vertices sum to $2m$, in every run

**(2)**

```math
K=m-\tfrac12\,\#\{\text{odd-length arcs between consecutive valleys}\}.
```

## 2. An exact interval expansion

For a word $u$ of $k$ rates on a path, let $w(u)$ be the probability that every arrival occurs at an endpoint of the remaining path. Set $w(u)=1$ for a single vertex. With endpoint rates $a_{\mathrm L},a_{\mathrm R}$ and total rate $A_u$, memorylessness gives

**(3)**

$$
w(u)=
\frac{a_{\mathrm L}w(u\setminus\mathrm L)+a_{\mathrm R}w(u\setminus\mathrm R)}{A_u}
\qquad (k\ge2).
$$

On the whole cycle let $w_C(a)$ be the probability that, after the first arrival at any vertex, every subsequent arrival is at an endpoint of the remaining path. With indices read modulo $n$,

**(4)**

$$
\mathbb E K(a)
=\sum_{k=1}^{n-1}(-1)^{k-1}
\sum_{i=0}^{n-1}w(a_i,\ldots,a_{i+k-1})
+(-1)^{n-1}w_C(a).
$$

To see this, call a vertex available at time $s$ if its clock has yet to ring and it has no accepted neighbor. Availability can only be lost. For a contiguous interval $I$, let $Q_I(s)$ be the probability that all its vertices are available, let $A_I$ be the sum of their rates, and set $H_I(s)=e^{A_I s}Q_I(s)$. All vertices of $I$ cease to be jointly available when one of their own clocks rings or when an available outside neighbor rings. Let $\partial I$ be the set of distinct outside neighbors. The instantaneous loss rates give

```math
H_I'(s)=-\sum_{b\in\partial I}a_b e^{-a_b s}H_{I\cup\{b\}}(s),
\qquad H_I(0)=1,\qquad H_C(s)=1.
```

Vertex $`i`$ is accepted with probability $`\int_0^\infty a_i e^{-a_i s}H_{\{i\}}(s)\,ds`$. Substitute the integrated loss equation repeatedly. Each added vertex gives a minus sign and an earlier integration time. For a fixed final proper interval, reading the times from earliest to latest removes one endpoint at a time. Every such order determines a unique starting vertex and sequence of extensions. When the final interval is the whole cycle, the earliest vertex may be arbitrary, after which the same endpoint rule applies. There is only one distinct outside neighbor at length $`n-1`$, so each whole-cycle order is counted once. This proves (4).

## 3. The contribution from intervals of length at most 13

Suppose $`n\ge14`$ and write $`1`$ for a fast clock and $`0`$ for a slow clock. Let $`\bar w_k`$ be the average of $`w`$ for the two alternating $`k`$-letter words. For a 13-letter word $`u=u_1\cdots u_{13}`$, write $`\mathrm{suf}_k u`$ for its length-$`k`$ suffix and define

```math
c(u)=\sum_{k=1}^{13}(-1)^{k-1}
\bigl[\bar w_k-w(\mathrm{suf}_k u)\bigr],
\qquad
s(u)=2u_{13}-1,\qquad d(u)=\mathbf 1_{\{u_{12}=u_{13}\}}.
```

Sum $c(u)$ over the 13-letter windows ending at the successive vertices of the cycle. This gives the alternating assignment's advantage $\Delta_{13}$ in the terms of (4) through length 13. The alternating cycle contains each phase equally often, and $d(u)$ counts each equal-rate edge once.

Put $x=\lambda-1$ and use the positive common denominator

$$
Q(x)=13!\prod_{j=2}^{13}\prod_{h=1}^{j-1}(j+hx).
$$

Every $Q(x)w(u)$ with $|u|\le13$ has integer coefficients. In (3), a mixed word of length $j$ with $h$ fast clocks uses the factor $j+hx$, and each branch visits any given length at most once. A homogeneous word of length $j$ has $w=2^{j-1}/j!$, whose denominator divides $13!$.

Form a directed graph with the 12-letter words as vertices. Every 13-letter word $u$ gives an edge from its 12-letter prefix to its 12-letter suffix, with polynomial

**(5)**

$$
P_u(x)=192Q(x)(x+2)^2c(u)-Q(x)x^2[4s(u)+3d(u)].
$$

The graph has 4096 states and 8192 edges. Each $P_u$ has integer coefficients and degree at most 80.

**Integer certificate.** For each $0\le j\le80$, there is an integer function $V_j$ on the states such that every edge satisfies

**(6)**

```math
[x^j]P_u(x)+V_j(\mathrm{suf}_{12}u)
-V_j(\mathrm{pref}_{12}u)\ge0.
```

The checker stores polynomials in increasing coefficient order and verifies exact division in (3). For each coefficient it initializes every $V_j$ to zero. Each round replaces the value at a state by the minimum of its current value and all sums of an outgoing edge coefficient and the previous value at its destination. After stabilization it checks (6) directly for every edge. All 81 checks pass, with at most 14 update rounds. [Window certificate checker](../code/cycle_clocks/verify_windows.py)

The cyclic windows form a closed walk in this graph. Summing (6) along the walk cancels the differences in $V_j$, so $\sum_u P_u(x)$ has nonnegative coefficients, with each window counted at every occurrence. Equal numbers of fast and slow clocks give $\sum_u s(u)=0$, and $\sum_u d(u)=D(a)$. Dividing (5) summed over the walk by $192Q(x)(x+2)^2$ yields

**(7)**

```math
\Delta_{13}\ge \tfrac1{64}\,D(a)t^2.
```

The correction $4s(u)$ in (5) depends on whether the final clock in the window is fast or slow. The corrections sum to zero around the balanced cycle.

## 4. Control of longer intervals

Write $`R=(\mathbb E K(a^*)-\mathbb E K(a))-\Delta_{13}`$. For $`D(a)>0`$, the tail estimate is $`|R|<D(a)t^2/100`$. For each actual interval of length $`k<n`$, use as its reference the alternating word with the same initial rate. The balance condition makes the sum of the reference terms equal to the corresponding sum for $`a^*`$. A difference occurs only in an interval containing an equal-rate edge, and at most $`(k-1)D(a)`$ intervals do.

An arrival order with $f$ fast clocks is most probable when the fast clocks all come first. Indeed, swapping an adjacent slow-then-fast pair in the order leaves its probability numerator fixed and decreases the denominator at the second step. For $1\le\lambda\le L$, the probability of any fixed order is bounded by

$$
M_k(L)=\max_{0\le f\le k}
\frac{1}{(k-f)!\prod_{j=1}^{f}(j+(k-f)/L)}.
$$

In particular, $M_k(\infty)=1/(\lfloor k/2\rfloor!\lceil k/2\rceil!)$. There are $2^{k-1}$ admissible endpoint orders on a path and $n2^{n-2}$ admissible orders on the whole cycle.

Near $\lambda=1$ use $q=\log\lambda$. For a fixed order with probability $p(q)$,

```math
|p''(q)|\le(k^2+k/4)\,M_k(L).
```

The logarithmic derivative of $p$ is the number of fast clocks minus the sum, over the successive steps, of the fraction of the remaining total rate contributed by fast clocks. Each such fraction $\alpha$ has derivative $\alpha(1-\alpha)$. At $q=0$ the linear term of $w$ is a linear function of the fast-clock indicators at the relative positions of the interval. Each relative position sees the same number of fast clocks when summed over the cycle in either assignment, so the linear terms cancel. The whole-cycle terms have the same first derivative by rotation symmetry and balance. This keeps both the factor $D(a)$ and the quadratic factor $t^2$ in the tail estimate.

The appendix obtains the bounds below by summing through $k=32$ and controlling the remaining terms with factorial estimates and a geometric series of ratio less than $1/4$. It includes the single whole-cycle term at $k=n$, using $n2^{n-2}\le D(a)(n-1)2^{n-1}$. The checker verifies the estimates with exact fractions. [Tail estimate](cycle-clock-tail.md) · [Tail checker](../code/cycle_clocks/verify_cycle_tail.py)

| Rate range $\lambda$ | Upper bound on $\lvert R\rvert/(D(a)t^2)$, rounded up to six decimals |
| --- | ---: |
| $(1,5/4]$ | 0.003396 |
| $[5/4,2]$ | 0.002188 |
| $[2,4]$ | 0.001967 |
| $[4,8]$ | 0.002381 |
| $[8,\infty)$ | 0.009451 |

Subtracting the uniform bound $1/100$ from $1/64$ in (7) gives $9/1600$, proving (1) for $n\ge14$. If $D(a)=0$, the assignment is alternating and (1) holds with equality.

## 5. The remaining small cycles

For $n=6,8,10,12$, condition directly on the first arrival. Write $F(G)$ for the expected number accepted on a graph with given rates. Set $F(\varnothing)=0$ and let $N[v]$ be the vertex $v$ together with its neighbors. Expectations add over components, and for a nonempty graph

$$
F(G)=1+\frac{\sum_{v\in V(G)}a_v F(G-N[v])}{\sum_{v\in V(G)}a_v}.
$$

Deleting the closed neighborhood of the first arrival on the cycle leaves a path on $n-3$ vertices. Put

$$
Q_r(x)=\prod_{j=1}^r\prod_{h=0}^j(j+hx),
\qquad N(a)=m(x+2)Q_{n-3}(x)\bigl(F(C_n,a)-1\bigr).
$$

The path recurrence makes $N(a)$ an integer polynomial, since the total rate of a path on $j$ vertices with $h$ fast clocks is $j+hx$ and the recursion always uses shorter residual paths. The cycle's total rate is $m(x+2)$. For each nonalternating balanced assignment on these four cycles, the checker verifies that all coefficients of

$$
1600(x+2)\bigl[N(a^*)-N(a)\bigr]
-9D(a)m x^2 Q_{n-3}(x)
$$

are nonnegative. This is (1) after multiplication by its positive common denominator. The four lengths contribute 18, 68, 250 and 922 nonalternating labeled assignments, respectively, for a total of 1258. [Small-cycle checker](../code/cycle_clocks/verify_small_cycles.py)

## Reproducing the checks

From the repository root, use Python 3.10 or newer in its default mode. The scripts use only the standard library.

~~~text
python code/cycle_clocks/verify_windows.py
python code/cycle_clocks/verify_cycle_tail.py
python code/cycle_clocks/verify_small_cycles.py
~~~

Penrose and Sudbury study equations for joint vacancy probabilities and correlations in blocking random sequential adsorption. Penrose and Rosoman study percolation with two rates fixed on the two parities of a square lattice. Fairfax-Ball asks whether rate choices can make terminal maximal independent sets equiprobable. The comparison here varies the assignment of two fixed rates in equal numbers on a finite even cycle. The literature search for this note did not locate this rearrangement result. [Penrose–Sudbury](https://arxiv.org/abs/math/0503519) · [Penrose–Rosoman](https://arxiv.org/abs/1102.0532) · [Fairfax-Ball](https://arxiv.org/abs/2611.26675)
