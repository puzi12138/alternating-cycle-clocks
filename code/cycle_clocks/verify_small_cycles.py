#!/usr/bin/env python3
"""Exact coefficient certificates for alternating-rate C6, C8, C10, C12.

Use Python 3.9 or newer, with the standard library alone. All coefficients
are integers in ascending powers of x = lambda - 1. We prove

    E(alternating) - E(word) >= (9/1600) * D * (x / (x + 2))**2,

where D counts the cycle edges with the same rate at both ends.
"""

from functools import lru_cache
from itertools import combinations


def add(left, right):
    result = [0] * max(len(left), len(right))
    for index, coefficient in enumerate(left):
        result[index] += coefficient
    for index, coefficient in enumerate(right):
        result[index] += coefficient
    return tuple(result)


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for first, a in enumerate(left):
        for second, b in enumerate(right):
            result[first + second] += a * b
    return tuple(result)


def product(polynomials):
    result = (1,)
    for polynomial in polynomials:
        result = multiply(result, polynomial)
    return result


@lru_cache(maxsize=None)
def denominator_ratio(upper, lower):
    """Return Q_upper / Q_lower, where Q_k = product(j + h*x)."""
    return product(
        rate_sum(length, fast)
        for length in range(lower + 1, upper + 1)
        for fast in range(length + 1)
    )


def rate_sum(length, fast):
    return (length, fast) if fast else (length,)


def clock_rate(is_fast):
    return (1, 1) if is_fast else (1,)


@lru_cache(maxsize=None)
def path_numerator(word):
    """Return Q_len * expected greedy cardinality on the indicated path."""
    length = len(word)
    if length == 0:
        return (0,)

    fast_count = sum(word)
    denominator = denominator_ratio(length, 0)
    after_dividing_by_total_rate = product(
        rate_sum(length, fast)
        for fast in range(length + 1)
        if fast != fast_count
    )
    weighted_children = (0,)
    for first, is_fast in enumerate(word):
        left = word[:max(0, first - 1)]
        right = word[first + 2:]
        scaled_children = (0,)
        for child in (left, right):
            scaled = multiply(
                path_numerator(child), denominator_ratio(length - 1, len(child))
            )
            scaled_children = add(scaled_children, scaled)
        weighted_children = add(
            weighted_children, multiply(clock_rate(is_fast), scaled_children)
        )

    return add(denominator, multiply(after_dividing_by_total_rate, weighted_children))


def cycle_subproblem_numerator(word):
    """Return (E(C)-1) * total_rate * Q_(len-3) for a cycle."""
    doubled = word + word
    weighted_paths = (0,)
    for first, is_fast in enumerate(word):
        open_path = doubled[first + 2:first + len(word) - 1]
        weighted_paths = add(
            weighted_paths, multiply(clock_rate(is_fast), path_numerator(open_path))
        )
    return weighted_paths


def verify(length):
    alternating = (0, 1) * (length // 2)
    alt_numerator = cycle_subproblem_numerator(alternating)
    other_phase = alternating[::-1]
    assert cycle_subproblem_numerator(other_phase) == alt_numerator
    path_denominator = denominator_ratio(length - 3, 0)
    half_length = length // 2

    checked = 0
    for indices in combinations(range(length), length // 2):
        fast_sites = set(indices)
        word = tuple(int(site in fast_sites) for site in range(length))
        if word in (alternating, other_phase):
            continue
        numerator = cycle_subproblem_numerator(word)
        difference = add(alt_numerator, tuple(-coefficient for coefficient in numerator))
        equal_edges = sum(word[site] == word[(site + 1) % length] for site in range(length))

        # The common denominator of the expectation difference is
        # half_length*(x+2)*Q_(length-3). Multiply the desired inequality by
        # the positive 1600*half_length*(x+2)**2*Q_(length-3).
        comparison = add(
            multiply((3200, 1600), difference),
            multiply((0, 0, -9 * equal_edges * half_length), path_denominator),
        )
        if comparison[:2] != (0, 0) or any(coefficient < 0 for coefficient in comparison):
            raise AssertionError((length, word, comparison))
        checked += 1

    print(f"C{length}: certified the quantitative bound for {checked} nonalternating placements.")
    return checked


if __name__ == "__main__":
    checked = sum(verify(length) for length in (6, 8, 10, 12))
    if checked != 1258:
        raise AssertionError(checked)
