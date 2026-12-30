"""Ten years after the last leap second (31 Dec 2016): under the old rules,
when would the next one have fallen, and of which sign?

Data: IERS 20 C04 (1962 - 20 Nov 2026) and finals2000A (IERS Rapid, observed
to 17 Dec 2026, predicted a year ahead), as shipped in the pip package
astropy-iers-data 0.2026.12.28.

Method
1. UT1-TAI = (UT1-UTC) - (TAI-UTC): a continuous record of Earth's angle.
2. Smooth LOD: subtract a fitted annual+semiannual cycle, then a centred
   365-day running mean.  "LOD now" = last 90 days of the deseasonalised
   series (end-of-record smoothing is noisy; reported both ways).
3. Analog ensemble: for every historical start day t0 (1962..), the future LOD
   is LOD_now + [LODs(t0+s) - LODs(t0)], i.e. today's rate plus the change the
   Earth actually made over the next s days from some past epoch.  Integrate to
   get UT1 drift, add the season cycle, start from today's UT1-UTC.
4. Trigger: under the old practice IERS inserted a leap second when UT1-UTC
   was heading past about -0.6 s (observed range at insertion -0.4..-0.7).
   Positive leap second if DUT1 < -0.6, negative if DUT1 > +0.6; hard limit 0.9
   reported as a sensitivity.
5. Backtest: the same forecast made from each 1 Jan 1975..2018, scored at
   +1, +3, +8 years, so the spread is calibrated, not assumed.
"""
import numpy as np

D = '/usr/local/lib/python3.13/site-packages/astropy_iers_data/data/'
a = np.loadtxt(D + 'eopc04.1962-now', comments='#')
mjd = a[:, 4]; dut = a[:, 7]; lod = a[:, 12] * 1e3   # ms
ls = []
for l in open(D + 'Leap_Second.dat'):
    if l.startswith('#') or not l.strip():
        continue
    p = l.split(); ls.append((float(p[0]), int(p[4])))
ls = np.array(ls)
idx = np.searchsorted(ls[:, 0], mjd, side='right') - 1
tai_utc = ls[idx, 1]
ut1tai = dut - tai_utc

# extend with finals2000A observed (I) values to 17 Dec 2026
fin = []
for l in open(D + 'finals2000A.all'):
    if len(l) > 68 and l[57] in 'IP':
        fin.append((float(l[7:15]), l[57], float(l[58:68])))
fin = np.array([(m, f == 'I', v) for m, f, v in fin])
obs = fin[(fin[:, 1] == 1) & (fin[:, 0] > mjd[-1])]
pred = fin[fin[:, 1] == 0]
mjd_now, dut_now = obs[-1, 0], obs[-1, 2]

# --- seasonal fit on 1990-2026 LOD (after removing a slow cubic spline-ish trend)
t = (mjd - 51544.5) / 365.25
w = 2 * np.pi * t
from numpy.polynomial import polynomial as P
sel = t > -10
# slow trend: 2-yr running mean, then seasonal fit to residual
k = 730
slow = np.convolve(lod, np.ones(k) / k, mode='same')
X = np.c_[np.cos(w), np.sin(w), np.cos(2 * w), np.sin(2 * w)]
c, *_ = np.linalg.lstsq(X[sel][k:-k], (lod - slow)[sel][k:-k], rcond=None)
season = X @ c
des = lod - season
run = np.convolve(des, np.ones(365) / 365, mode='same')
valid = np.arange(len(mjd)) < len(mjd) - 183      # centred mean is honest here

def season_ut(m):
    """UT1 contribution of the seasonal LOD cycle (s), zero-mean."""
    tt = (m - 51544.5) / 365.25; ww = 2 * np.pi * tt
    # dUT/dt = -LOD; integrate cos/sin terms (ms/day -> s)
    days = 365.25
    return -1e-3 * days * (c[0] * np.sin(ww) / (2 * np.pi) - c[1] * np.cos(ww) / (2 * np.pi)
                           + c[2] * np.sin(2 * ww) / (4 * np.pi) - c[3] * np.cos(2 * ww) / (4 * np.pi))

print('seasonal LOD amplitudes (ms): annual %.3f, semiannual %.3f' %
      (np.hypot(c[0], c[1]), np.hypot(c[2], c[3])))
print('annual mean LOD by year (ms):')
for y in range(2016, 2027):
    s = (t >= y - 2000) & (t < y - 1999)
    print('  ', y, '%.3f' % des[s].mean(), '(%d d)' % s.sum())
lod_now90 = des[-90:].mean()
lod_now_run = run[valid][-1]
print('deseasonalised LOD, last 90 d: %.3f ms; centred 365-d mean ending %s: %.3f ms'
      % (lod_now90, mjd[valid][-1], lod_now_run))
print('UT1-UTC now (MJD %d): %.4f s' % (mjd_now, dut_now))


def ensemble(lod0, dut0, m0, horizon_days, starts):
    """Return array [n_starts, horizon] of DUT1 (no leap seconds)."""
    out = []
    for i in starts:
        dl = run[i:i + horizon_days] - run[i]
        drift = -1e-3 * np.cumsum(lod0 + dl)            # s
        ms = m0 + np.arange(1, horizon_days + 1)
        out.append(dut0 + drift + season_ut(ms) - season_ut(m0))
    return np.array(out)


def first_cross(paths, lim):
    pos = np.argmax(paths < -lim, axis=1).astype(float)
    pos[~(paths < -lim).any(axis=1)] = np.inf
    neg = np.argmax(paths > lim, axis=1).astype(float)
    neg[~(paths > lim).any(axis=1)] = np.inf
    return pos, neg


H = int(365.25 * 9)
nv = valid.sum()
starts = np.arange(0, nv - H, 30)
print('\nanalog starts: %d (every 30 d, %d..%d)' % (len(starts), 1962, int(2000 + t[starts[-1]])))
for lname, l0 in (('90-d', lod_now90), ('365-d', lod_now_run)):
    paths = ensemble(l0, dut_now, mjd_now, H, starts)
    for lim in (0.6, 0.9):
        pos, neg = first_cross(paths, lim)
        first = np.minimum(pos, neg)
        yrs = 2026.96 + first / 365.25
        print(f'LOD_now {lname} ({l0:.2f} ms), trigger |DUT1|>{lim}: '
              f'P(positive first)={np.mean(pos < neg):.2f}, P(negative first)={np.mean(neg < pos):.2f}, '
              f'P(none by 2035.9)={np.mean(~np.isfinite(first)):.2f}; '
              f'median first {np.median(yrs[np.isfinite(yrs)]):.1f}, '
              f'10-90% {np.percentile(yrs[np.isfinite(yrs)],10):.1f}-{np.percentile(yrs[np.isfinite(yrs)],90):.1f}')
        if lname == '90-d' and lim == 0.6:
            pos20 = (pos < 365.25 * (2027.38 - 2026.96))
            print('   P(positive leap second needed before 20 May 2027) = %.2f' % pos20.mean())
            yr27 = paths[:, int(365.25 * 1.0)]
            print('   DUT1 at end-2027: median %.3f, 10-90%% %.3f..%.3f  (IERS Rapid predicts %.3f)'
                  % (np.median(yr27), *np.percentile(yr27, [10, 90]), pred[-1, 2]))
            p35 = paths[:, -1]
            print('   DUT1 at end-2035 (no leaps): median %.2f, 10-90%% %.2f..%.2f s'
                  % (np.median(p35), *np.percentile(p35, [10, 90])))

# --- backtest: forecast made 1 Jan of year Y with the same recipe
print('\nbacktest (forecast from 1 Jan Y using last-90-d deseasonalised LOD):')
errs = {1: [], 3: [], 8: []}; inside = {1: [], 3: [], 8: []}
for Y in range(1975, 2019):
    m0 = 51544.5 + (Y - 2000) * 365.25
    j = np.searchsorted(mjd, m0)
    l0 = des[j - 90:j].mean()
    # analog starts strictly from data before Y (no peeking)
    st = np.arange(0, j - H, 30)
    st = st[st + H < j] if (st + H < j).sum() > 30 else np.arange(0, nv - H, 30)  # early years: fall back
    paths = ensemble(l0, ut1tai[j], mjd[j], H, st)
    for h in errs:
        k = int(365.25 * h)
        if j + k >= len(mjd):
            continue
        truth = ut1tai[j + k]
        q10, q50, q90 = np.percentile(paths[:, k - 1], [10, 50, 90])
        errs[h].append(truth - q50); inside[h].append(q10 <= truth <= q90)
for h in errs:
    e = np.array(errs[h])
    print(f'  +{h} yr: n={len(e)}, median |err| {np.median(np.abs(e)):.2f} s, '
          f'rms {np.sqrt(np.mean(e**2)):.2f} s, truth inside 10-90% band {np.mean(inside[h]):.2f}')

# --- the receding negative leap second: forecast date of DUT1=+0.6 made at
#     each 1 Jan using constant last-90-d LOD (Agnew-style naive extrapolation)
print('\nnaive constant-rate forecast, made each 1 Jan:')
for Y in range(2019, 2027):
    m0 = 51544.5 + (Y - 2000) * 365.25
    j = min(np.searchsorted(mjd, m0), len(mjd) - 1)
    l0 = des[j - 90:j].mean(); d0 = dut[j]
    rate = -l0 * 1e-3 * 365.25          # s/yr
    if rate > 0:
        print(f'  {Y}: LOD {l0:+.2f} ms, DUT1 {d0:+.3f}, gains {rate:.3f} s/yr -> negative leap ~{Y + (0.6 - d0) / rate:.1f}')
    else:
        print(f'  {Y}: LOD {l0:+.2f} ms, DUT1 {d0:+.3f}, loses {-rate:.3f} s/yr -> positive leap ~{Y + (-0.6 - d0) / rate:.1f}')

# --- calibration: how wrong is "LOD now" as a guess of the next year's mean?
print('\nLOD_now error (next-365-d mean minus last-90-d estimate), 1 Jan 1965..2025:')
offs = []
for Y in range(1965, 2026):
    j = np.searchsorted(mjd, 51544.5 + (Y - 2000) * 365.25)
    if j + 365 > len(mjd):
        continue
    offs.append(des[j:j + 365].mean() - des[j - 90:j].mean())
offs = np.array(offs)
print('  n=%d mean %+.3f sd %.3f ms; 10-90%% %+.2f..%+.2f' % (len(offs), offs.mean(), offs.std(), *np.percentile(offs, [10, 90])))


def ensemble_j(lod0, dut0, m0, horizon, starts, offsets):
    return np.concatenate([ensemble(lod0 + o, dut0, m0, horizon, starts) for o in offsets])


print('backtest with LOD_now jitter (leave-one-year-out offsets):')
inside = {1: [], 3: [], 8: []}; errs = {1: [], 3: [], 8: []}
yrs = list(range(1965, 2026))
for Y in range(1975, 2019):
    m0 = 51544.5 + (Y - 2000) * 365.25
    j = np.searchsorted(mjd, m0)
    l0 = des[j - 90:j].mean()
    st = np.arange(0, j - H, 60)
    o = np.delete(offs, yrs.index(Y))
    paths = ensemble_j(l0, ut1tai[j], mjd[j], H, st, o[::3])
    for h in inside:
        k = int(365.25 * h)
        if j + k >= len(mjd):
            continue
        q10, q50, q90 = np.percentile(paths[:, k - 1], [10, 50, 90])
        truth = ut1tai[j + k]
        inside[h].append(q10 <= truth <= q90); errs[h].append(truth - q50)
for h in inside:
    e = np.array(errs[h])
    print(f'  +{h} yr: n={len(e)}, median |err| {np.median(np.abs(e)):.2f} s, inside 10-90% {np.mean(inside[h]):.2f}')

print('\ncalibrated forecast from 17 Dec 2026:')
st = np.arange(0, nv - H, 30)
for lname, l0 in (('90-d', lod_now90), ('365-d', lod_now_run)):
    paths = ensemble_j(l0, dut_now, mjd_now, H, st, offs)
    for lim in (0.6, 0.9):
        pos, neg = first_cross(paths, lim)
        first = np.minimum(pos, neg); fy = 2026.96 + first[np.isfinite(first)] / 365.25
        print(f'  {lname} trigger {lim}: P(+ first) {np.mean(pos < neg):.2f}, P(- first) {np.mean(neg < pos):.2f}, '
              f'P(none to 2035.9) {np.mean(~np.isfinite(first)):.2f}, P(any before 20 May 2027) {np.mean(first < 365.25*0.42):.3f}, '
              f'median {np.median(fy):.1f} (10-90% {np.percentile(fy,10):.1f}-{np.percentile(fy,90):.1f})')
    y27 = paths[:, 365]
    print('    DUT1 end-2027: median %.3f, 10-90%% %.3f..%.3f (IERS Rapid %.3f)' % (np.median(y27), *np.percentile(y27, [10, 90]), pred[-1, 2]))
    p = paths[:, -1]
    print('    DUT1 end-2035, no leaps: median %.2f, 10-90%% %.2f..%.2f' % (np.median(p), *np.percentile(p, [10, 90])))
