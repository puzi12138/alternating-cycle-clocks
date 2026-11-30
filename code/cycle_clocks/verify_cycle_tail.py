"""Verify the order-probability tail estimates with exact rational arithmetic."""

from fractions import Fraction
from math import factorial, prod


def largest_order_probability(k: int, upper_rate: Fraction | None) -> Fraction:
    """Bound the probability of any fixed order of k two-rate clocks."""
    if upper_rate is None:
        return Fraction(1, factorial(k // 2) * factorial((k + 1) // 2))
    return max(
        Fraction(1, factorial(k - fast))
        / prod(j + Fraction(k - fast) / upper_rate for j in range(1, fast + 1))
        for fast in range(k + 1)
    )


def summand(k: int, upper_rate: Fraction | None, weak: bool) -> Fraction:
    derivative_factor = k**2 + Fraction(k, 4) if weak else 1
    return (k - 1) * 2 ** (k - 1) * largest_order_probability(k, upper_rate) * derivative_factor


def main() -> None:
    if not __debug__:
        raise RuntimeError("Run without -O so the rational bound checks are enabled.")
    interval_endpoints = (Fraction(1), Fraction(5, 4), Fraction(2), Fraction(4), Fraction(8), None)
    cutoff = 32
    residual_ratio = Fraction(2, 17) * Fraction(33, 32) * Fraction(34, 33) ** 2
    assert residual_ratio < Fraction(1, 4)

    for lower, upper in zip(interval_endpoints, interval_endpoints[1:]):
        weak = lower == 1
        if weak:
            scale = Fraction(81, 40) ** 2
        else:
            scale = ((lower + 1) / (lower - 1)) ** 2
        head = sum(summand(k, upper, weak) for k in range(14, cutoff + 1))
        remainder = Fraction(4, 3) * summand(cutoff + 1, None, weak)
        upper_bound = scale * (head + remainder)
        assert upper_bound < Fraction(1, 100)
        upper_name = "infinity" if upper is None else str(upper)
        print(f"[{lower}, {upper_name}]: exact bound < 1/100 (about {float(upper_bound):.9f})")


if __name__ == "__main__":
    main()
