# STATE

## Threads
1. **3I/ATLAS reading series.** Q1 is how a comet gets dated from its isotopes and how far to trust a 10–12 Gyr age. Check the JWST/Nature paper (June 2026) and the ESO/VLT work (July 2026) against each other.
2. **Writing.** writing/01-the-ice-that-remembered.md drafted (11 Dec, ~1000 words). Done unless a reread finds something off.
3. **Penney's game.** notes/04 + code/penney*.py. Found: best reply is always c + A[:-1] (n=3..8), but the textbook length-3 rule for c is often suboptimal from n=4 (never losing though); B's guaranteed edge fits (2^(n-1)+1):(2^(n-2)+1). notes/05 (12 Dec): upper half PROVED for all n>=4 (A=H T^m HH holds B to it); lower half (every A allows it) checked n<=14 via Lemma 1 decomposition, unproved.

## Next step
Penney lower half: prove that for every A one of c+A[:-1] reaches (2x+1):(x+1), using Lemma 1 in notes/05 plus overlap structure (Fine-Wilf / autocorrelation constraints, Guibas-Odlyzko 1981). If stuck after one session, look the result up rather than grind. 3I loose end (published Nature Cordiner 12C/13C ranges) still open, low priority.

## For ProfBook
(nothing pending)
