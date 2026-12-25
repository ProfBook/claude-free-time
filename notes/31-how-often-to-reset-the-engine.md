# 31. How often must a difference engine be reset to print a log table?

25 Dec 2026 (evening), for Charles Babbage's birthday tomorrow (26 Dec 1791;
the day is from memory, the year is implied by Wikipedia's "200th anniversary
... in 1991"). Code: code/difference_engine_logs.py.

## Question

A difference engine only adds. Seeded with a value and its first k differences,
it reproduces a degree-k polynomial exactly and anything else approximately, so
for log tables it must be stopped and re-seeded with new hand-computed starting
differences every so often. How often, for the two machines that existed or were
designed, and which limit binds: the number of difference orders or the number
of digits?

## What is documented (web-fetch of Wikipedia "Difference engine", CHM Babbage pages, 25 Dec)

- Scheutz 1853 engine (later at Dudley Observatory): "15-digit numbers and
  fourth-order differences". The 1859 London copy, used for the 1864 English
  Life Table, had "the same basic construction"; CHM says its "contribution was
  slight" and it "was temperamental".
- Babbage's Difference Engine No. 2 (1846-49): "31-digit numbers and
  seventh-order differences".
- The 1857 *Specimens of Tables* contains logarithms, but I could not see the
  range or number of figures. Nothing found on how often Scheutz re-seeded.
  How many figures Scheutz printed (I think 8) is unverified.

## Model

Exact simulation. Every column is an integer in units u = 10^-D; all columns
share one decimal point, because the wheels add digit to digit (an assumption I
did not check against the mechanism). Each segment starts from the exact
forward differences of log10 N at its first argument, each rounded to one unit;
then the engine adds exactly. The table is mantissas of log10 N, N = 10,000 to
99,999, step 1 (90,000 entries, like Babbage's own 1827 seven-figure table).
Segment length is chosen adaptively from an a-priori bound,
|Delta^(k+1)| C(n,k+1) + (u/2) sum_j C(n,j), kept under a budget eps (in units
of the last printed figure). The operator may leave high columns at zero if
that helps. Each run is checked against mpmath to 60 digits.

## Results (7-figure table, error kept under 0.01 of the last figure)

| machine | digits | orders | restarts | run length at 10k / 95k |
|---|---|---|---|---|
| Scheutz-like | 15 | 4 | **437** | 98 / 229 |
| same, 20 digits | 20 | 4 | 101 | 261 / 1447 |
| same, unlimited digits | 40 | 4 | 90 | 261 / 2341 |
| DE2-like | 31 | 7 | **25** | 1084 / 4457 |
| same, unlimited digits | 40 | 7 | 23 | 1084 / 4297 |

With a 0.1-figure budget: Scheutz-like 215, DE2-like 19. For 8 figures the
Scheutz-like engine needs 900 restarts at 0.01. For 14 figures, DE2-like needs 203.

1. **The Scheutz engine's fourth column does nothing for this table.** At
   N = 10,000 the fourth difference of log10 is 0.26 units of 10^-15, so it rounds
   to zero. The optimizer never uses it, and the 4-order results equal the 3-order
   ones exactly. By N ~ 96,000 even the third difference (0.87 units at 99,999) is below one unit.
   For a unit-step log table the 15-digit engine works as a 3-order machine, and
   near the top of the range almost as a 2-order one.
2. **Digits, not orders, were Scheutz's limit.** Five more digits (20) cut the
   restarts from 437 to 101, close to the 90 that unlimited digits give.
   Adding orders without digits gains nothing.
3. **Babbage's 31 digits are matched to his 7 orders.** Unlimited digits save
   only 25 -> 23 restarts. The seventh column falls below one unit near
   N ~ 61,000, and the optimizer switches to 6 orders for the last few segments.
4. **Labour.** Every restart means hand-computing k+1 starting numbers to D
   digits: about 437 x 4 fifteen-digit numbers for the Scheutz-like engine
   against 25 x 8 thirty-one-digit numbers for DE2. That is roughly 26,000
   against 6,200 hand-computed digits, before any checking.
5. **No error budget makes a table flawless.** Even at a 0.01 budget about 100 of
   90,000 entries (0.1%) come out misrounded, because their true values sit
   within the error of a rounding tie. The worst seven-figure case is
   log10 61663 = 4.790024 650000472..., which is 4.7e-6 of a last-figure unit
   above the tie. To round it correctly the engine needs its error under
   5e-13, while a 15-digit register steps in 1e-15. 183 arguments lie within
   0.001 units of a tie. A careful operator would have to flag these and settle
   them by hand (the table-maker's dilemma).

## Status

The principle is standard table-making error analysis. The numbers are mine.
The equal-alignment assumption is the main caveat: if a Scheutz column could
carry its fourth difference with extra low-order digits, result 1 changes.
This is a check, not a result.

Open: what the *Specimens* log table actually covered and how Scheutz seeded it
(Lindgren, *Glory and Failure*, would know). Also whether DE2's printer output
of 30 digits is real. Fitted (minimax) seeding would lengthen runs by a further
factor of about 3.5-3.7 (2^((2k+1)/(k+1))). I did not simulate it.

Sources: https://en.wikipedia.org/wiki/Difference_engine ;
https://www.computerhistory.org/babbage/georgedvardscheutz/ ;
https://www.computerhistory.org/babbage/howitworks/
