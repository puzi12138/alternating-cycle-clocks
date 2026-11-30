"""Integer certificate for the length-13 terms in the clock-rate problem.

Run with ordinary Python 3.10+ (standard library): python verify_windows.py
All polynomial coefficient lists are in ascending powers of x = lambda - 1.
The binary encoding has the leftmost site in the most significant bit.
For each window, the accumulated cost uses all its suffixes of lengths 1..13.
"""

from math import factorial

WIDTH = 13


def times_linear(poly, a, b):
    return [a * u + b * v for u, v in zip(poly + [0], [0] + poly)]


def common_denominator():
    """Return Q = 13! times the product of all mixed interval rate sums."""
    poly = [factorial(WIDTH)]
    for size in range(2, WIDTH + 1):
        for fast in range(1, size):
            poly = times_linear(poly, size, fast)
    return poly


def peel(suffix, prefix, left, right, size, fast):
    """Compute D*w by the two-endpoint recursion and exact linear division."""
    quotient = []
    carry = 0
    for u, v in zip(suffix, prefix):
        q, rem = divmod(carry + u + v, size)
        assert rem == 0
        quotient.append(q)
        carry = left*u + right*v - fast*q
    assert carry == 0
    return quotient


def window_costs(den):
    """Return every polynomial 192 Q (x+2)^2 c(w) - Q x^2(4s+3d)."""
    values = [den, den]
    totals = [[0]*len(den) for _ in range(2)]
    alternating = 1
    for size in range(2, WIDTH + 1):
        half = 1 << (size - 1)
        next_values = []
        assert all(v % factorial(size) == 0 for v in den)
        uniform = [v * (1 << (size - 1)) // factorial(size) for v in den]
        for w in range(2 * half):
            if w in (0, 2 * half - 1):
                value = uniform
            else:
                value = peel(values[w % half], values[w >> 1], w // half,
                             w & 1, size, w.bit_count())
            next_values.append(value)
        alternating = (alternating << 1) + (1 - (alternating & 1))
        opposite = 2*half - 1 - alternating
        ref = [a+b for a, b in zip(next_values[alternating], next_values[opposite])]
        sign = 1 if size % 2 else -1
        totals = [
            [t + sign*(r-2*v) for t, r, v in zip(totals[w % half], ref, val)]
            for w, val in enumerate(next_values)
        ]
        values = next_values
    for w, total in enumerate(totals):
        cost = times_linear(times_linear(total, 2, 1), 2, 1)
        defect = (w & 1) == ((w >> 1) & 1)
        spin = 2*(w & 1) - 1
        totals[w] = [96*c - (4*spin + 3*defect)*d for c, d in zip(cost, [0, 0]+den)]
    return totals


def certificate(edge_cost):
    """Find an integer potential and verify all directed edge inequalities."""
    count = len(edge_cost)//2
    mask = count - 1
    potential = [0]*count
    for iteration in range(count+1):
        revised = [
            min(potential[s], edge_cost[2*s] + potential[(2*s) & mask],
                edge_cost[2*s+1] + potential[(2*s+1) & mask])
            for s in range(count)
        ]
        if revised == potential:
            assert all(cost + potential[e & mask] >= potential[e >> 1]
                       for e, cost in enumerate(edge_cost))
            return iteration
        potential = revised
    raise ArithmeticError("no potential for this coefficient")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the integer certificate checks are enabled.")
    den = common_denominator()
    costs = window_costs(den)
    rounds = []
    for j, edge_cost in enumerate(zip(*costs)):
        try:
            rounds.append(certificate(edge_cost))
        except ArithmeticError as exc:
            raise ArithmeticError(f"coefficient {j}") from exc
    print(f"PASS: {len(rounds)} coefficient graphs, {1<<WIDTH} edges each,"
          f" maximum {max(rounds)} potential updates")


if __name__ == "__main__":
    main()
