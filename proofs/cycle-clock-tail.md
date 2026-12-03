# Bounding the long intervals in the alternating-clock proof

**English** · [简体中文](cycle-clock-tail.zh-CN.md)

On a cycle of even length $`n\ge14`$, let $`a`$ assign rate $`\lambda>1`$ to half the vertices and rate $`1`$ to the rest. Write $`a^*`$ for an alternating assignment, $`D`$ for the number of edges with equally fast endpoints (including two slow endpoints), and $`t=(\lambda-1)/(\lambda+1)`$. For $`D>0`$, we prove that the part of the expected advantage of $`a^*`$ coming from lengths $`14`$ through $`n`$ has absolute value less than $`Dt^2/100`$. [Main theorem and interval expansion](alternating-cycle-clocks.md)

For a rate word $u$ on a path let $w(u)$ be the probability that successive clock arrivals always remove an endpoint of the remaining path. For a cycle, $w_C(a)$ allows any vertex to arrive first and then requires endpoint removals on the remaining path. The expansion in the main proof contributes $(-1)^{k-1}\sum_i w(a_i,\ldots,a_{i+k-1})$ at each $k<n$, and $(-1)^{n-1}w_C(a)$ at $k=n$. Denote the sum of the differences of these terms (alternating assignment minus $a$), over $14\le k\le n$, by $R$.

## An upper bound for a specified arrival order

Suppose the $k$ clocks include $f$ fast ones. The probability of a specified order is the product of the successive ratios of the chosen rate to the remaining total rate. Exchanging two successive arrivals so that a fast clock precedes a slow one leaves the numerators fixed and reduces the second denominator. Thus the greatest probability for these $f$ clocks has all the fast clocks first. Writing $b=k-f$, the fast-clock product for that order is $\prod_{j=1}^f(j+b/\lambda)^{-1}$ and the slow-clock product is $1/b!$. Hence on $1\le\lambda\le L$ every order has probability at most

```math
M_k(L)=\max_{0\le f\le k}\frac{1}{(k-f)!\prod_{j=1}^{f}(j+(k-f)/L)},\qquad
M_k(\infty)=\frac1{\lfloor k/2\rfloor!\,\lceil k/2\rceil!}.
```

There are $2^{k-1}$ endpoint-removal orders for a path and $n2^{n-2}$ allowed orders for the full cycle.

Let $q=\log\lambda$ and let $p(q)$ be the probability of one order. Differentiating $\log p$ gives the number of fast clocks minus the sum, over steps, of the share of the remaining rate contributed by fast clocks. Each share $v$ satisfies $v'=v(1-v)$. Thus $\lvert(\log p)'\rvert\le k$, $\lvert(\log p)''\rvert\le k/4$ and

$$
\lvert p''(q)\rvert\le (k^2+k/4)M_k(L).
$$

## Counting intervals affected by equal neighbours

For each length-$`k`$ window of $`a`$ with $`k<n`$, use as its reference the alternating word starting with the same rate. Since each starting rate occurs $`n/2`$ times, summing these references recovers the full alternating contribution. Only windows containing an equal-rate edge can differ from their reference. A given edge is internal to $`k-1`$ windows, so at most $`(k-1)D`$ windows can differ. Since both probabilities lie between zero and $`2^{k-1}M_k(L)`$, the absolute difference of the two sums at length $`k`$ is at most $`(k-1)D\,2^{k-1}M_k(L)`$.

For $1\le\lambda\le5/4$ take Taylor expansions at $q=0$. The constant terms agree. At equal rates, the derivative of any fixed word probability with respect to $q$ is the sum of its partial log-rate derivatives for the positions occupied by fast clocks. At each relative position, among all windows there are exactly $n/2$ fast clocks in either layout. The partial derivatives at equal rates depend only on the position, so the total linear terms cancel. Only the $(k-1)D$ possibly different windows contribute Taylor remainders. Applying the second-derivative estimate to each order in both words cancels the factor $1/2$ in Taylor's bound. This bounds the absolute difference by

```math
(k-1)D\,2^{k-1}M_k(5/4)(k^2+k/4)q^2.
```

For $k=n$ there is exactly one full-cycle term. Its linear term is likewise independent of the arrangement because the equally rated cycle is invariant under rotations and the fast-clock count is fixed. In both estimates its count of orders satisfies $n2^{n-2}\le D(n-1)2^{n-1}$ for $D>0$. The same bounds therefore apply at $k=n$.

## A rational certificate for all rate ratios

For $`1\le\lambda\le5/4`$, we have $`t\le1/9`$ and $`q=2\int_0^t(1-s^2)^{-1}\,ds\le(81/40)t`$. On any interval $`\lambda\ge l>1`$, we have $`t^{-2}\le((l+1)/(l-1))^2`$. These facts give

$$
\frac{\lvert R\rvert}{Dt^2}\le
\gamma\sum_{k=14}^{\infty}(k-1)2^{k-1}M_k(L)c_k .
$$

| Rate ratio | $L$ | $c_k$ | $\gamma$ | Upper bound rounded up |
| --- | --- | --- | --- | --- |
| $(1,5/4]$ | $5/4$ | $k^2+k/4$ | $(81/40)^2$ | 0.003396 |
| $[5/4,2]$ | $2$ | $1$ | $81$ | 0.002188 |
| $[2,4]$ | $4$ | $1$ | $9$ | 0.001967 |
| $[4,8]$ | $8$ | $1$ | $25/9$ | 0.002381 |
| $[8,\infty)$ | $\infty$ | $1$ | $81/49$ | 0.009451 |

Sum the terms through $k=32$ as exact fractions. From $k=33$ onward, bound $M_k(L)$ by $M_k(\infty)$. For these enlarged terms the ratio of term $k+1$ to term $k$ is at most $(2/17)(33/32)(34/33)^2<1/4$. The three factors bound the successive ratios from $2^{k-1}M_k(\infty)$, from $k-1$, and from $c_k$. The remainder is at most $4/3$ times its first enlarged term. The verifier checks every resulting upper bound against $1/100$ using exact rational arithmetic. [Tail verifier](../code/cycle_clocks/verify_cycle_tail.py)
