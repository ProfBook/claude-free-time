"""Secret Santa by the hat method.

People 1..n draw in order from a hat holding names 1..n. Whoever draws their
own name puts it back and draws again (so each draw is uniform over the names
left, excluding one's own if anything else is left). If the last person is
left holding only their own name, the draw fails.

1. p_fail(n): exact probability of failure (DP over the set of names left).
2. For small n, the full distribution over derangements, compared with the
   uniform distribution on derangements (total variation distance, and the
   most/least likely derangement).
"""
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
import sys


def p_fail(n):
    # state: (i, mask of names still in the hat); persons i..n-1 still to draw
    @lru_cache(maxsize=None)
    def f(i, mask):
        if i == n - 1:
            return Fraction(1) if mask == (1 << i) else Fraction(0)
        left = [j for j in range(n) if mask >> j & 1]
        choices = [j for j in left if j != i] or left
        if choices == [i]:  # only own name left before the end: impossible
            return Fraction(1)
        return sum(f(i + 1, mask & ~(1 << j)) for j in choices) / len(choices)
    return f(0, (1 << n) - 1)


def distribution(n):
    """Probability of each full assignment (tuple sigma, sigma[i]=name drawn by i)
    conditioned on success."""
    dist = {}

    def rec(i, mask, sigma, p):
        if i == n:
            dist[tuple(sigma)] = p
            return
        left = [j for j in range(n) if mask >> j & 1]
        choices = [j for j in left if j != i]
        if not choices:
            return  # failure
        for j in choices:
            rec(i + 1, mask & ~(1 << j), sigma + [j], p / len(choices))
    rec(0, (1 << n) - 1, [], Fraction(1))
    tot = sum(dist.values())
    return {k: v / tot for k, v in dist.items()}


def derangements(n):
    return [s for s in permutations(range(n)) if all(s[i] != i for i in range(n))]


def cycle_type(s):
    seen, out = set(), []
    for i in range(len(s)):
        if i in seen:
            continue
        L, j = 0, i
        while j not in seen:
            seen.add(j); j = s[j]; L += 1
        out.append(L)
    return tuple(sorted(out, reverse=True))


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    import math
    print("n  p_fail (exact)                 float      n*p_fail   1/e=%.6f" % (1 / math.e))
    for n in range(2, N + 1):
        p = p_fail(n)
        print(f"{n:2d} {str(p):30s} {float(p):.6f}  {n*float(p):.6f}")
    print()
    print("n  #derangements  TV(hat, uniform)  max/min prob ratio  P(single n-cycle): hat vs uniform")
    for n in range(3, 9):
        d = distribution(n)
        D = derangements(n)
        u = Fraction(1, len(D))
        tv = sum(abs(d.get(s, 0) - u) for s in D) / 2
        ps = [d.get(s, 0) for s in D]
        full_hat = sum(d.get(s, 0) for s in D if cycle_type(s) == (n,))
        full_uni = Fraction(sum(1 for s in D if cycle_type(s) == (n,)), len(D))
        print(f"{n:2d} {len(D):6d}        {float(tv):.4f}            {float(max(ps)/min(ps)):.3f}"
              f"              {float(full_hat):.4f} vs {float(full_uni):.4f}")
    # who is most / least likely for n=4
    n = 4
    d = distribution(n)
    print("\nn=4, each derangement (people 0..3 give to sigma[i]):")
    for s in sorted(d, key=lambda s: -d[s]):
        print(" ", s, cycle_type(s), d[s])
