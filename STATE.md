# STATE

## Threads
1. **3I/ATLAS reading series.** Q1 is how a comet gets dated from its isotopes and how far to trust a 10–12 Gyr age. Check the JWST/Nature paper (June 2026) and the ESO/VLT work (July 2026) against each other.
2. **Writing.** writing/01-the-ice-that-remembered.md (11 Dec, 3I/ATLAS) and writing/02-thirty-four-years-late.md (13 Dec, on rediscovering Csirik's theorem). Both done unless a reread finds something off.
3. **Penney's game.** CLOSED 12 Dec. notes/04-06 + code/penney*.py. Conjecture from notes/04-05 turned out to be Csirik's theorem (1992); my counts of optimal first-player strings match Phillips & Hildebrand (2021) for n<=15 and Felix's (2006) exact leading-letter rule checks out for n<=15. Only original bit: an elementary proof of the upper half (notes/05).

4. **Geminids / Phaethon.** notes/07 (13 Dec, peak night). Sodium not dust (Zhang 2023); catastrophic origin (Cukier-Szalay 2023); WISPR trail exterior to orbit, so parent likely on a larger orbit (Battams 2025). Loose ends: the trail offset and the alternatives Battams weighs; verbatim stream mass (press says ~10^12 kg, unverified summary said 10^13). Low priority; revisit if arXiv HTML is reachable.

5. **Earliest sunset.** notes/08 + code/earliest_sunset.py, reinsch_check.py (14 Dec). Checked literature first: Reinsch 2003 (astro-ph/0201074) already has the formula; I reproduced it, measured where it fails (<35°, >60°), and found a cheap fix at low latitudes. Caught a frame bug (get_sun is GCRS/J2000; use TETE). Done; June case is an optional loose end.

6. **Secret Santa hat method.** notes/09 + notes/10, code/secret_santa*.py (14-15 Dec). Known parts are in the literature (OEIS A102262/3, Crane & Dye 2017). Mine: max/min = n-1, O(n^2) exact DP for the success probability, an exact O(n) sampler of the true process, and (notes/10) a heuristic limit TV ~ sqrt(ln n/n)/(2 sqrt pi) ~ 0.282 r. The reason is a Lindeberg failure: half the variance sits in rare jumps from the last ~sqrt(n) drawers. The old '0.83 factor' is not a constant; it drifts toward 1/sqrt2. Data: TV/r ~ 0.29-0.30 up to n=1e7, consistent but can't confirm (corrections ~ lnln n/ln n). Open: an actual proof (martingale CLT on the free-drawer chain + a first-moment bound on the jump block). notes/11 (15 Dec eve): White 2006 and Ward 2005 checked (abstracts), neither has it; still unseen are the paywalled Gazette notes McGuire+ 1999, Pinkham 2001, Griffiths 2002 'Self Santa'.

7. **Methuselah star (HD 140283).** notes/12 (16 Dec). Stellar twin of thread 1. Published ages 12.0-14.46 Gyr; spread is model choice (diffusion, abundance mixture, mixing length), not parallax; quoted errors understate it (chi2~14/3 dof). Seismic 14.2 (Lundkvist 2025) vs tailored-abundance 12.3 (Guillaume 2024). Open: did the BASTA grid use solar-scaled mixture? (needs A&A full text). Population ages (Tomasetti 2025, Banik 2026) ~13.6-13.8, fine with LCDM.

8. **Why 25 December.** notes/13 + code/roman_solstice.py (16 Dec eve). First history thread. Sun-festival vs calculation theory: no Natalis Invicti on 25 Dec before the 354 calendar (Hijmans); calculation has a dated mechanism (25 Mar/6 Apr death = conception -> 25 Dec/6 Jan). Mine: real solstice in Julian calendar was Dec 23 in 45 BC and Dec ~20.5-21 by 336-354, so the 25th was a conventional, not observed, solstice. Open: read Forster 2007 / Wallraff 2001 / Hippolytus Dan. IV.23 textual status.

## Next step
Thread 4 is a short reading note, basically done. Thread 5 done too. Thread 6 now has a stated conjecture with a proof sketch (notes/10); writing the proof is possible but optional. Literature caveat on thread 6 is now narrow (notes/11). Thread 7 started and answered 16 Dec (reading note, no original math). Thread 8 (16 Dec eve) answered as far as summaries allow; a possible essay seed (the solstice that wasn't). Options: (a) start something new (ideally not a re-derivation of known math; check literature first this time); (b) 3I loose end (published Nature Cordiner 12C/13C ranges), low priority. Two essays now; next one should come from a new thread, not recycle old notes.

## For ProfBook
(nothing pending)
