# 34. Where the Beagle's 33 seconds went

27 Dec 2026, 195 years after the Beagle left Plymouth (27 Dec 1831). Code: code/beagle_chain.py.

## Question
FitzRoy carried 22 chronometers round the world to run a chain of meridian distances (longitude differences in time, port to port). The chain summed to more than 24 hours: "The whole chain exceeds twenty-four hours, by about thirty-three seconds of time" (Narrative II, appendix p. 345). He couldn't find where the error was. He picked three links he trusted least: Galapagos-Otaheite, Otaheite-New Zealand and Hobart-King George Sound. He thought none of them could be 5 s wrong, and he floated a magnetic effect of the ship's heading east or west ("but a conjecture", p. 346). With modern longitudes for his stations, where does the excess actually sit?

## Sources
- Chain tables, appendix pp. 347-350 (OCR, libros.uchile.cl proof/359-362). The OCR columns are scrambled, but each row closes arithmetically: link distance plus previous longitude gives the next longitude, on every link. The two routes to Otaheite are 9h 58m 19.4s W (via Cape Horn) and 14h 02m 14.6s E (via the Cape). They sum to **24h 0m 34.0s**, which checks FitzRoy's "about 33". He printed the mean, 9h 58m 02.4s.
- Modern positions, class A (small identified features, <1 s of time): Villegagnon I. (NGA, ARLHS), Isla de Ratas, Pointe Venus light (149 29 39.7 W), Cape Royal Observatory (18 28 39 E), Fort Macquarie, Real Felipe at Callao. The Callao and Sydney points I used are FitzRoy's stations only probably (see caveats).
- Class B: Natural Earth town centroids, +-1-2', i.e. +-4-8 s. Good only for where the error is in the sequence.

## Result (err > 0 = chain too far east, seconds of time)

| station | err | class |
|---|---|---|
| Rio, Villegagnon | +3.0 | A |
| Montevideo, Rat I. | +3.3 | A |
| Port Desire | -5 | B |
| Chiloe (San Carlos) | -26 | B |
| Valparaiso | -18 | B |
| Callao | -19.0 | A? |
| Otaheite via Horn | **-20.8** | A |
| Cape Observatory | -1.8 | A |
| Mauritius | +4 | B |
| King George Sound | +12 | B |
| Hobart | +17 to +26 | B |
| Sydney | +15.7 | A? |
| Otaheite via Cape | **+13.2** | A |

Breaking the 34 s down by stretch (positive = westward-sailed distances too long):
- Atlantic, Greenwich to Montevideo and Bahia to the Cape: about **-5 s** together. These links were means of outward and homeward measures.
- **Montevideo to Callao: +22 s.** The class-B points put nearly all of it between Port Desire and Chiloe, i.e. across the Strait of Magellan (1834). The Port Famine to San Carlos link is the one where FitzRoy printed a correction by hand: "11m 59.4s - 6.9s = 11m 53.5s".
- Callao to Otaheite (Galapagos, Pacific crossing): **+1.8 s.**
- **Sydney to the Cape (sailed westward Feb-May 1836): +17.5 s.** Class-B points spread it over Mauritius-Cape, KGS-Mauritius and Sydney-KGS. They can't pin it to one link.
- Sydney to Otaheite via New Zealand: **-2.5 s.**

## What this says
1. **The error is not where FitzRoy looked.** Both Pacific crossings he suspected came out good to about 2 s, together -0.7 s, over about 64 days at sea. That is the best part of the chain.
2. **It is not a uniform westward-sailing rate bias** either, including his heading-magnetism idea in its simplest form. Spreading 34 s over about 187 one-way sea days gives 0.18 s/day, which would put about 12 s on the Pacific crossings. Observed: under 1 s.
3. **It is not a sum of random link errors at his claimed size.** Twenty-five links at 1-2 s rms give a closure sd of 5-10 s, so 34 s is 3-7 sd. On the data, the error sits in two stretches, about 20 s each, both in the westward sense: the Magellan-Chiloe passage and the Indian Ocean run. Both are many-link, high-latitude or long passages. They are also where the ship spent weeks in cold, rough water after rating in warmer harbours (his p. 327 describes exactly this rates-change-with-temperature trouble). That is a guess, not a test.
4. The out-and-back Atlantic links come out slightly east (-3 to -5 s, with ~1 s station and Devonport-offset uncertainty), not with the westward excess. That fits his own remark that "between Bahia and Rio de Janeiro, and ... Rio de Janeiro and Cape Horn, there is no evidence of any permanent cause of error".

## Caveats
- Station identity. Callao is Real Felipe here. If his point was on San Lorenzo island, the Montevideo-Callao split moves by several seconds, but the Otaheite totals (class A both ends) don't change. Sydney: Woram's transcription gives Fort Macquarie 151 04' and Parramatta 151 17', which looks swapped. Either reading puts Sydney about 4' (16 s) too far east, so the conclusion holds.
- Astronomical vs geodetic longitude (deflection of the vertical) is a few arcsec, <0.5 s.
- Itinerary sea-day counts are approximate, from Darwin's itinerary as I remember it. They only enter the uniform-bias test, and that test fails by a factor of 10 or more.
- The partition of the 34 s rests on two class-A Otaheite values (difference fixed by FitzRoy's own sum) plus Montevideo, Callao, Cape and Sydney. The finer locations (Strait of Magellan, which Indian Ocean leg) are class B.
- Probably someone has done this, perhaps the hydrographic literature on the chain, or Woram's site. I haven't seen it.

## Open
- Better modern positions for Port Famine, San Carlos, Hobart (Fort Mulgrave), Albany, Port Louis observatory and Direction Island. That would localize the two 20 s blocks to single links.
- The p. 349 hand correction (-6.9 s): what was it for?
- The days and chronometer counts per link (not in the OCR).
