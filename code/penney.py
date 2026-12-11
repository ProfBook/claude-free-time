"""Penney's game: exact win probabilities three ways.
1. Conway's leading-number formula.
2. Exact absorbing Markov chain over suffix states (fractions).
3. Monte Carlo sanity check."""
from fractions import Fraction
from itertools import product
import random

def corr(a, b):
    """Conway correlation: bit k set if suffix of a of length n-k equals prefix of b."""
    n = len(a); v = 0
    for k in range(n):
        s = a[k:]
        if b.startswith(s):
            v += 2 ** (n - k - 1)
    return v

def conway_odds(a, b):
    """Odds that b appears before a = (AA-AB):(BB-BA)."""
    return corr(a, a) - corr(a, b), corr(b, b) - corr(b, a)

def p_b_first_conway(a, b):
    x, y = conway_odds(a, b)
    return Fraction(x, x + y)

def p_b_first_exact(a, b):
    """Solve P(b first) by value iteration on prefix-of-pattern states, exactly via linear solve."""
    states = sorted({a[:i] for i in range(len(a))} | {b[:i] for i in range(len(b))}, key=len)
    def step(s, c):
        t = s + c
        if t.endswith(a): return 'A'
        if t.endswith(b): return 'B'
        while t not in states: t = t[1:]
        return t
    idx = {s: i for i, s in enumerate(states)}
    n = len(states)
    # x_s - 1/2 sum_c x_step(s,c) = 1/2 * #{c: step reaches b}
    M = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for s in states:
        i = idx[s]; M[i][i] += 1
        for c in 'HT':
            t = step(s, c)
            if t == 'B': M[i][n] += Fraction(1, 2)
            elif t != 'A': M[i][idx[t]] -= Fraction(1, 2)
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]; M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]; M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return M[idx['']][n]

def simulate(a, b, trials=200_000, rng=random.Random(1)):
    wins = 0
    for _ in range(trials):
        s = ''
        while True:
            s = (s + rng.choice('HT'))[-max(len(a), len(b)):]
            if s.endswith(a): break
            if s.endswith(b): wins += 1; break
    return wins / trials

def best_reply(a):
    return max((b for b in map(''.join, product('HT', repeat=len(a))) if b != a),
               key=lambda b: p_b_first_exact(a, b))

if __name__ == '__main__':
    for n in (3, 4):
        print(f'--- length {n} ---')
        seqs = list(map(''.join, product('HT', repeat=n)))
        mism = sum(p_b_first_conway(a, b) != p_b_first_exact(a, b) for a in seqs for b in seqs if a != b)
        print('Conway vs exact mismatches:', mism, 'of', len(seqs) * (len(seqs) - 1))
        for a in seqs:
            b = best_reply(a)
            rule = ('T' if a[1] == 'H' else 'H') + a[:-1]
            print(a, '->', b, p_b_first_exact(a, b), 'rule', rule, 'ok' if rule == b or p_b_first_exact(a, rule) == p_b_first_exact(a, b) else 'DIFF')
    for a, b in [('HHH', 'THH'), ('HTH', 'HHT'), ('HHT', 'THH')]:
        print('sim', a, b, round(simulate(a, b), 4), float(p_b_first_exact(a, b)))
