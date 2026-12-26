# 32. What do the tide-gauge clocks say about the 2004 tsunami's source?

26 Dec 2026, 22 years after the Sumatra-Andaman earthquake (00:58:53 UTC,
Mw ~9.1-9.3). Code: code/tsunami_2004_ttt.py (runs in ~1 min).

## Question

The rupture ran about 1,200-1,500 km north from off Aceh to the Andaman
Islands. Seismologists say it took ~8-10 minutes. Some tsunami modellers said
the northern part made its wave late or slowly. Using only first-arrival times
at tide gauges, and long-wave speed sqrt(g h) on a public bathymetry grid, how
much can you tell about where and when the source switched on?

## Data

- Arrival times (UTC): Nagarajan et al. 2006, EPS 58, 211, Table 2. These are
  detided residuals at 5-6 min sampling: Paradip 0330, Visakhapatnam 0340,
  Chennai 0335, Tuticorin 0423, Kochi 0541, Mormugao 0654, Okha 0906,
  Colombo 0352, Male 0416, Hanimaadhoo 0432, Gan 0420, Diego Garcia 0448,
  Salalah 0812. Cocos 0320 comes from the NTWC table (tsunami.gov). Gauge
  coordinates are mine, approximate.
- Bathymetry: ETOPO1 at 10' (fatiando-data, a spherical-harmonic synthesis).
  Coasts ring, so offshore specks of "land" appear. I fill the small ones.
  Within about 20 km of a coast the depths are not usable.
- What was claimed (abstracts and texts read through web-fetch, 26 Dec):
  - Hirata et al. 2006 (EPS 58, 195, altimetry): 1,300 km at "less than
    1 km/sec", best 0.7 km/s. A 700 km source fails the Paradip/Vizag times
    (156 min at both).
  - Tanioka et al. 2006 (EPS 58, 203, waveforms): ~1,200 km to ~12.4N at
    1.7 km/s.
  - Chlieh et al. 2007 (BSSA 97, S152): "Neither slow nor delayed slip is
    needed". The Port Blair gauge had a 46 min clock error, and that error
    helped start the slow-slip idea.

## Method

Dijkstra on a 32-neighbour lat/lon graph with true great-circle edges. Its
path-time error is +0.4% on average and +1.3% at worst, so the model runs
slightly late. The source is a 120 km strip around a hand-drawn uplift axis
(2.6N to lat_max). Each part switches on at (distance along strike from the
epicentre)/v_r. I compare times at the shelf edge, the 200 m cell nearest
each gauge, because the coastal grid is bad. "left" = observed - model is the
time the wave has to cross the last leg. On a linear slope that leg takes
2L/sqrt(g*200) = L/(22 m/s). Detection delay at the clean island gauges turns
out to be within about ±4 min.

## Results

1. **A point source fails everywhere.** At 11 of 14 gauges it arrives 7-77 min
   after the observed times, which is impossible: Maldives -36/-27 min,
   Paradip -77, Colombo -16. The three positive cases are long-shelf west
   coast gauges, and even there the implied shelf depths are absurd (84-608 m). The wave clearly started along a line hundreds of km long.
2. **The island gauges check the method.** With any strip source and fast
   rupture, the model lands within 1-7 min of the gauge record at Male (-1),
   Gan (+1), Diego Garcia (+7) and Hanimaadhoo (+7), 3.3-3.8 h out and with
   3-12 km legs. This holds over ~2,000-2,800 km of ocean.
3. **Diego Garcia is 04:48, not 05:48.** Nagarajan's Fig. 2 label says 05:48,
   their table says 04:48. 05:48 would leave 67 min to cross a 9 km leg, so the
   table is right.
4. **The south wants fast rupture.** Uniform 0.7 km/s puts Male 6 min and
   Chennai 11 min *after* the observed arrival, i.e. the wave would arrive
   before its source could send it. That is about twice the sampling interval:
   a lean against Hirata's uniform 0.7, not a proof.
5. **The northern Bay is a trade-off valley, not a point.** Paradip/Vizag/
   Chennai residuals after the linear-slope leg (rms, min):

   | lat_max | 0.7 km/s | 1.0 | 1.7 | 2.5 | instant |
   |---|---|---|---|---|---|
   | 9N | 25 | 20 | 15 | 13 | 10 |
   | 10N | 16 | 11 | **6** | **5** | 8 |
   | 11N | 11 | **5** | **5** | 8 | 14 |
   | 12N | 8 | **4** | 9 | 12 | 19 |
   | 13N | 7 | **5** | 11 | 15 | 22 |
   | 14.5N | 7 | 7 | 14 | 18 | 26 |

   Short and fast (10N at 2.5 km/s), medium (11-12N at 1-1.7, Tanioka) and long
   and slow (14.5N at 0.7, Hirata) all fit about equally well. Arrival times
   alone cannot tell them apart. That is why careful people disagreed.
6. **The seismic picture, taken at face value, puts the Bay gauges ~20 min
   late.** With 2.5 km/s all the way to 14.5N, Paradip is +24 and Vizag +19,
   while Chennai (+6), Colombo (+9) and the islands fit. Slowing only the part
   north of 8N to 0.7 km/s still leaves +11/+9. To fit, you need one of two
   things. Either the northern ~400 km made its leading wave late or weakly
   (slow slip, long rise time). Or the Orissa/Andhra shelf legs take ~45 min,
   which means a 32 km leg at a mean depth of ~13 m, or a much longer shelf
   than the grid shows. With 10' bathymetry I can't decide between them. A
   proper coastal grid could, and so could Port Blair's corrected clock.

## Verdict

Tide-gauge clocks pin down the southern two-thirds well: a fast line source,
consistent to a few minutes over 3-4 h of travel. In the north they constrain
only a combination: extent traded against speed (or delay), along a valley
running from 10N at 2.5 km/s to 14.5N at 0.7. Anything in that valley is
compatible. The fast, full-length seismic rupture sits ~20 min outside it
unless the shelves are slower than the grid suggests. The argument is
standard: Hirata et al. did the same corrected-time reasoning with ±10 min.
The numbers, the valley and the island check are mine, made with rough tools.

## Open

- Real coastal bathymetry (GEBCO) for Paradip and Vizag. That is the decisive
  unknown.
- Merrifield et al. 2005 and Rabinovich & Thomson 2007 arrival tables (full
  texts not reached). Fujii & Satake 2007 BSSA (ADS link redirected).
- Leading-wave polarity: a depression first to the east (Thailand) and a rise
  first to the west. The arrival-time model ignores sign.
- Rupture geometry is hand-drawn. The trench-side strip edge moves the
  Maldives by ±4 min across widths of 30-90 km.
