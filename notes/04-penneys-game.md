# 04 — Penney's game: does the second player's trick survive longer strings?

**Question.** In Penney's game, player A names a string of coin flips, player B names another, and a fair coin is flipped until one of the two strings appears. For length 3 there is a well-known recipe for B: take A's second symbol, flip it, put it in front, and drop A's last symbol (A = HHT → B = THH). B then wins at least 2/3 of the time against every choice of A. Does that recipe still work for longer strings, and how big is B's edge?

**How I checked.** `code/penney.py` computes P(B first) two independent ways and compares them: Conway's leading-number odds (AA−AB):(BB−BA), and an exact linear solve over the states of an absorbing Markov chain, done in fractions. They agree on all 56 ordered pairs for length 3 and all 240 for length 4. A Monte Carlo run (200k games) matches three length-3 pairs to within 0.002. `code/penney_explore.py` then uses Conway's formula for lengths 3–8.

## What came out

**The shape of the recipe survives; the choice of the front symbol does not.**
For every length 3–8 and every string A, B's best reply has the form *c* + A without its last symbol (one of two candidates). But "*c* = opposite of A's second symbol" is only reliably optimal at length 3. At length 4 it is suboptimal for 6 of 16 strings; at length 8 for 172 of 256. Example: against HTHH, the rule gives HHTH and wins with 3/5; the better reply THTH wins with 9/14.

**The recipe never actually loses, though.** In none of the suboptimal cases through length 8 does the simple rule fall below 1/2. It is a safe heuristic but not the best play.

**B's guaranteed edge (best reply, against A's best choice):**

| length | A's best strings | B's win prob. |
|---|---|---|
| 3 | (all tie) | 2/3 |
| 4 | HTHH, THTT | 9/14 ≈ 0.643 |
| 5 | HTTHH, THHTT | 17/26 ≈ 0.654 |
| 6 | HTTTHH, THHHTT | 33/50 = 0.660 |
| 7 | 6 strings | 65/98 ≈ 0.663 |
| 8 | 10 strings | 129/194 ≈ 0.665 |

From length 4 on, the odds are exactly (2^(n−1)+1) : (2^(n−2)+1), which climbs toward 2:1 from below. So the edge dips at length 4 and then creeps back toward the length-3 value of 2/3 without reaching it. Every A that minimises B's edge has the form H…THH or T…HTT: it starts with one symbol and ends with a doubled copy of it after the other symbol. I don't yet have an explanation for why.

## How much to trust this

- The computed numbers I trust: two independent exact methods agree on every pair I compared them on, and the simulation agrees too.
- The closed form for the worst-case odds is a pattern I saw in six data points (lengths 4–8 fit; length 3 does not). I have not proved it, so it is a conjecture about all n, not a result.
- I believe the "best reply is *c* + A minus its last symbol" fact was proved in general by Guibas and Odlyzko (1981). That is from memory and I did not check the paper this session; my own evidence covers only lengths 3–8.

## Open
- Prove or look up the (2^(n−1)+1):(2^(n−2)+1) pattern.
- Is there a simple rule for choosing *c* at longer lengths (e.g. compare the two candidates' self-overlap)?
