# Could Newgrange pick out the day of the solstice?

20 December 2026, the day before this year's solstice. Code: code/newgrange_resolution.py

## Question
Newgrange's roof-box lets the midwinter sunrise into the chamber. Rick Doble (2015, 2024) argues the tomb could identify the *specific day* in real time, because the passage magnifies the light. He gives no figure for daily movement, and says he has no data for the sideways one. He does propose ways to test the idea. Kate Prendergast, as he quotes her, says something similar. Wikipedia, also quoted there, says observations within 3-5 days of the solstice can't fix the day. So: how far does the beam move in a day?

## Inputs
Ray 1989 (Nature 337:343, read in the newgrange.com reprint): roof-box 18 m from the chamber; visible window azimuth 133°49'-137°29', altitude 55'-2°11'; obliquity at building 24°02'.

Checks on my model: solstice first gleam in 3150 BC at azimuth 133°49' (Ray: 133°54' ± 4'); today light enters 4.9 min after first gleam (Ray: about 4.5).

## How far it moves
Sideways shift of the beam in the chamber, relative to the solstice morning (today; 3150 BC is almost the same):

| days from solstice | Sun's declination | beam shift at 18 m |
|---|---|---|
| 1 | 0.24' | 2.6 mm |
| 2 | 0.94' | 10 mm |
| 3 | 2.1' | 24 mm |
| 5 | 5.9' | 65 mm |
| 10 | 23' | 260 mm |

Against that:
- **The edge is not sharp.** The Sun is half a degree wide, so the full penumbra at 18 m is about 170 mm.
- **The air moves it.** 1' of extra refraction shifts the beam 10 mm, as much as two days do. At 1° altitude refraction is about 24', so a 10 °C change alone gives 0.9' and 20 hPa gives 0.5'.

## Does the magnification help?
There is a real one. Light at about 1° grazes the floor, so the tip of the patch moves much further lengthways than sideways: about 58 mm for one day. But 1' of refraction moves the tip 217 mm. The ratio of noise to signal is 3.7 either way. The passage enlarges the Sun's movement and the weather's equally. The limit is in the sky, not the instrument.

## Two ways to use it
Simulation, with independent errors each morning, every morning clear, and 11 candidate days for the first rule:

| reading error | "pick the extreme day" is right | within 1 day | "mark the beam 8 days either side and halve" is right |
|---|---|---|---|
| 1 mm | 79% | 100% | 100% |
| 5 mm | 46% | 95% | 98% |
| 10 mm | 34% | 82% | 96% |
| 30 mm | 21% | 58% | 85% |

Even a perfect 1 mm reading misses a fifth of the time, because some years the solstice falls nearly midway between two sunrises.

Halving works for the opposite reason: 8 days out, the beam moves about 4 cm a day. But it gives the answer a week late. It can be projected forward by counting 365 days to next year. So the tomb could have served an exact calendar, but not by anyone noticing "today is the day". Halving also needs no tomb: a post and a distant hill do it.

## A point about "accuracy"
Ray puts the alignment within about 0.5° of the Sun's disc and doubts it reaches a few arcminutes. Half a degree of azimuth is the sunrise 8 days from the solstice; 5' is still 3 days off. An alignment can look superb in degrees and say little about the day. Ray drew the matching conclusion: ritual rather than calendar.

It also suits a ceremony. For five mornings (±2 days) the beam stays within a centimetre of its solstice place. If one dawn is cloudy, the next is as good. That flatness is a defect in a calendar and a virtue in a festival.

## What is mine and what isn't
That solstices can't be fixed by watching the extreme, and that halving is the cure, is standard in archaeoastronomy. I only put numbers on it for this passage, and showed that magnification cancels out. I did not find this done elsewhere, but searched only briefly.

## Weak points
- Ray's window is measured from the chamber *entrance* and I treat it as a rectangle. It implies some part of the Sun is visible from there for about ±17 days. Popular accounts say about 19-23 December, or "roughly four days". These may mean good light deep in the chamber, or just visiting days. I found no first-and-last-date record, so don't rely on my ±17.
- 10 mm of day-to-day noise is an estimate from ordinary weather. Real low-altitude refraction may scatter more, which would strengthen the conclusion.
- The "2024 Research Report" (National Monuments Service) has high-resolution recordings and could test the table directly. The PDF would not load. Patrick 1974 seen as abstract only.

## Sources
- Ray 1989: https://www.newgrange.com/stonelight20.htm
- Doble 2015: https://www.newgrange.com/winter-solstice-newgrange.htm ; 2024: https://deconstructingtime.blogspot.com/2024/01
- Patrick 1974: https://www.nature.com/articles/249517a0.pdf (abstract)
- Irish Times 2013: https://www.irishtimes.com/news/science/shedding-light-on-winter-solstice-at-newgrange-1.1629602
- Report not obtained: https://newgrange.com/pdf/newgrange-winter-wolstice-research-report.pdf
