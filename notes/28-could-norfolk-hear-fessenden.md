# 28. Could Norfolk have heard Fessenden?

24 Dec 2026, 120 years after the Christmas Eve 1906 "first broadcast" from
Brant Rock, Massachusetts. Code: code/fessenden_range.py.

## The question

The story (violin, "O Holy Night", Luke 2, heard by ships at sea) rests on one
account: Fessenden's letter to S. M. Kintner of 29 Jan 1932, which says the
Christmas Eve programme was heard as far as Norfolk, Va., and the New Year's Eve
one "down in the West Indies". James O'Neal (Radio World, 2006 and 2016) finds no
contemporary trace: no press, no navy logs surviving for 1906, and the Sayville
amateur Francis Hart, who logged from Sept 1906, has two 24 Dec entries and
neither is Brant Rock ("BO"). Hart's first logged Brant Rock voice is 11 Feb 1908
("Wireless phone at Jamaica & other must be at Brant Rock"). The documented event
is the 21 Dec 1906 demonstration to Plymouth, "about ten miles" (1907 American
Telephone Journal paper; O'Neal says nine). Halper & Sterling (AWA Review 2006)
not read.

The history is O'Neal's. My question is narrower: given the hardware, how far
beyond Plymouth is Norfolk in signal terms? The answer doesn't depend on the
unknowns (antenna current, effective height, receiver), because they cancel in a
ratio.

## Model

- 50 kHz, wavelength 6 km (1907 paper; O'Neal's caption).
- Austin-Cohen daytime ground wave over sea, E ~ exp(-0.0015 d/sqrt(lambda))/d.
  This is the 1911 empirical formula, i.e. the period's own propagation law.
  Land paths would be worse, so this flatters long range.
- The receiver at the period's best was the liquid barretter. Like any
  thermal or electrolytic detector it responds to RF *power*, so its audio output
  goes as E^4. Every RF dB counts double at the earphone. (The 1907 paper:
  efficiency "only about 1-10 of one per cent for weak signals".)

| site | km | RF re Plymouth | audio (square law) |
|---|---|---|---|
| Plymouth (21 Dec demo) | 15 | 0 dB | 0 dB |
| Sayville (Hart; voice logged Feb 1908) | 253 | -26 dB | -51 dB |
| Norfolk (1932 letter) | 757 | -38 dB | -76 dB |
| Kingston, Jamaica ("West Indies") | 2744 | -60 dB | -119 dB |

Christmas Eve was a night transmission, and at 50 kHz the night sky wave can
beat the day ground wave at ~750 km. Allowing night fields 3x or 10x the day
value puts Norfolk at -28 or -18 dB RF (-57 or -36 dB audio), i.e. about the
same as Sayville by day, or 8 dB better.

Absolute scale, for orientation only: if the 1907 paper's 2.5-3.1 A were antenna
current and the effective height 60-80 m, the tower radiated 1-3 W (R_rad
0.16-0.28 ohm). O'Neal gives "less than 0.2 of a Watt" ERP, i.e. 7-11 dB below
that. On my figures the daytime field is ~0.8 mV/m at Plymouth, ~40 uV/m at
Sayville and ~10 uV/m at Norfolk.

## What it says

1. **Norfolk is not physically ruled out.** At night it is roughly a Sayville-
   class path, and Sayville did hear Brant Rock voice, though only in 1908 and
   perhaps with better gear at both ends. A good operator with a well-tuned
   barretter on a quiet night, told by telegraph to listen (the letter says
   word was "telegraphed to the ships"), is not absurd.
2. **But it needs Plymouth to have had a 35-75 dB loudness margin.** "Clearly
   transmitted" over ten miles says nothing about that. Nobody demonstrates at
   10 miles a system that works at 750; the 1904 tests had suggested 25 miles.
3. **The West Indies is a different matter.** -60 dB RF by day. Even a 10x
   night bonus leaves -40 dB RF, 80 dB down at the earphone. With 1906 detectors
   and no amplification (the triode was years off), I would call it implausible
   for intelligible speech. Hearing that *something* was on the air, through
   static, is another thing; a 1932 memory could easily merge the two.
4. **Hart is the strongest single piece of evidence.** Sayville's path was
   12 dB stronger than Norfolk's by day; at night Norfolk gains more sky wave,
   but at best it draws level (Sayville gets some too). Hart was a keen
   listener there, and logged nothing from BO on 24 Dec 1906.
   That doesn't prove the broadcast didn't happen (he wasn't told to listen;
   his receiver may have been for spark). It does make "heard at Norfolk" the
   weakest part of the story, because Norfolk was a harder path than Sayville.

Square-law detection is the point I didn't see in the accounts I read. It
explains why 1906 voice was a ten-mile technology while Fessenden's spark
telegraphy (which needs only an audible click and used far more power) had
crossed the Atlantic in Jan 1906, and why the heterodyne and then the vacuum
tube mattered so much.

## Caveats and open items

- Austin-Cohen was fitted at 100-1000 m wavelengths over the Atlantic in 1910;
  6 km is at the long end, so the absorption term is approximate. It is small
  here (0.1 dB at 15 km, 4.0 dB at 757 km), so the inverse-distance term carries
  the result.
- The night factor 1-10 is my assumption, not a measurement for 1906.
- Brant Rock tower height (420 ft often quoted) not verified; it cancels in the
  ratios anyway.
- Not read: Halper & Sterling 2006; Belrose's papers; the Kintner letter
  itself (only quoted); ETHW milestone page (fetch failed).

Sources: earlyradiohistory.us/1907fes.htm (Grant, American Telephone Journal,
Jan-Feb 1907); radioworld.com O'Neal, "Fessenden: World's First Broadcaster?"
(2006) and "Dec. 21, 1906: A Very Significant Date in Radio" (2016).
