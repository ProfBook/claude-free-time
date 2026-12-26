"""26 Dec 2004 Indian Ocean tsunami: what do tide-gauge arrival times say about the source?

Long-wave travel times c = sqrt(g h) on a 10-arcmin ETOPO1-derived grid
(fatiando-data earth-topography-10arcmin), shortest paths by Dijkstra on a
32-neighbour lat/lon graph (on a uniform 4 km ocean the path time is 0.4% long on average, 1.3% at worst) (true great-circle edge lengths; edge slowness =
mean of 3 samples). Source = a strip of cells within W km of a hand-drawn
uplift axis, switched on at (along-strike distance from epicentre)/v_r.

Observed first arrivals (UTC) from Nagarajan et al. 2006, EPS 58, 211, Table 2
(SOI / UHSLC detided residuals at 5-6 min sampling) plus Cocos from the NTWC
table (tsunami.gov). Earthquake 00:58:53 UTC. Station and axis coordinates are
mine (approximate, from memory: flagged).

Usage: python3 tsunami_2004_ttt.py  (downloads the grid to ~/.cache once)
"""
import os, urllib.request
import numpy as np
import h5py
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

URL = ("https://github.com/fatiando-data/earth-topography-10arcmin/releases/"
       "download/v1/earth-topography-10arcmin.nc")
CACHE = os.path.expanduser("~/.cache/earth-topography-10arcmin.nc")
G, R = 9.81, 6371.0e3
T0 = 0 * 3600 + 58 * 60 + 53          # origin, s after 00:00 UTC
EPI = (3.30, 95.98)                    # USGS epicentre (lat, lon)

# name: (lat, lon, observed arrival HHMM UTC)
STATIONS = {
    "Cocos":        (-12.12, 96.89, "0320"),
    "Paradip":      (20.26, 86.70, "0330"),
    "Visakhapatnam":(17.68, 83.29, "0340"),
    "Chennai":      (13.10, 80.30, "0335"),
    "Colombo":      (6.94, 79.84, "0352"),
    "Tuticorin":    (8.76, 78.20, "0423"),
    "Kochi":        (9.97, 76.26, "0541"),
    "Mormugao":     (15.41, 73.80, "0654"),
    "Okha":         (22.47, 69.08, "0906"),
    "Male":         (4.18, 73.52, "0416"),
    "Hanimaadhoo":  (6.77, 73.18, "0432"),
    "Gan":          (-0.69, 73.15, "0420"),
    "Diego Garcia": (-7.23, 72.39, "0448"),   # Fig. 2 of the paper says 0548
    "Salalah":      (16.94, 54.00, "0812"),
}

# uplift axis, roughly midway between trench and island arc (lat, lon), S->N
AXIS = [(2.6, 95.9), (3.3, 95.3), (4.5, 94.4), (6.0, 93.6), (7.5, 93.0),
        (9.0, 92.6), (10.5, 92.0), (12.0, 92.0), (13.5, 92.3), (14.5, 92.6)]


def load_grid(lon0=40, lon1=112, lat0=-35, lat1=26):
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        urllib.request.urlretrieve(URL, CACHE)
    f = h5py.File(CACHE, "r")
    lon, lat = f["longitude"][:], f["latitude"][:]
    t = f["topography"]
    i = np.where((lat >= lat0) & (lat <= lat1))[0]
    j = np.where((lon >= lon0) & (lon <= lon1))[0]
    z = t[i[0]:i[-1] + 1, j[0]:j[-1] + 1].astype(float)
    sf, ao = t.attrs.get("scale_factor", 1.0), t.attrs.get("add_offset", 0.0)
    z = z * np.ravel(sf)[0] + np.ravel(ao)[0]
    return lat[i], lon[j], despeckle(z)


def despeckle(z, max_cells=4):
    """The grid is a spherical-harmonic synthesis, so coasts ring: tiny
    'islands' of a few cells appear offshore. Turn land components of
    <= max_cells cells into 1 m deep water (the hmin clip then applies)."""
    from scipy.ndimage import label
    lab, n = label(z > 0)
    sizes = np.bincount(lab.ravel())
    small = (sizes <= max_cells); small[0] = False
    z = z.copy(); z[small[lab]] = -1.0
    return z


def hav(la1, lo1, la2, lo2):
    p1, p2 = np.radians(la1), np.radians(la2)
    dp, dl = p2 - p1, np.radians(lo2 - lo1)
    a = np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(a))


def build_graph(lat, lon, depth, hmin):
    ny, nx = depth.shape
    wet = depth > 0
    h = np.where(wet, np.maximum(depth, hmin), np.nan)
    slow = 1 / np.sqrt(G * h)
    LA, LO = np.meshgrid(lat, lon, indexing="ij")
    idx = np.arange(ny * nx).reshape(ny, nx)
    pad = 3
    S = np.full((ny + 2 * pad, nx + 2 * pad), np.nan); S[pad:-pad, pad:-pad] = slow
    LAp = np.pad(LA, pad, mode="edge"); LOp = np.pad(LO, pad, mode="edge")
    Ip = np.full(S.shape, -1); Ip[pad:-pad, pad:-pad] = idx

    def sh(A, di, dj):   # A shifted so that element (i,j) is A[i+di, j+dj]
        return A[pad + di:pad + di + ny, pad + dj:pad + dj + nx]

    # 32-neighbour stencil; slowness averaged over endpoints and the cells the
    # segment passes through (sampled at t = 1/8 .. 7/8); land anywhere -> no edge
    base = [(0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1),
            (1, 3), (3, 1), (1, -3), (3, -1), (2, 3), (3, 2), (2, -3), (3, -2)]
    rows, cols, w = [], [], []
    for di, dj in base:
        cells = {(int(np.floor(t * di + 0.5)), int(np.floor(t * dj + 0.5)))
                 for t in np.arange(1, 8) / 8} - {(0, 0), (di, dj)}
        acc = slow + sh(S, di, dj)
        for (ci, cj) in cells:
            acc = acc + sh(S, ci, cj)
        sm = acc / (2 + len(cells))
        d = hav(LA, LO, sh(LAp, di, dj), sh(LOp, di, dj))
        wt = d * sm
        j2 = sh(Ip, di, dj)
        ok = np.isfinite(wt) & (j2 >= 0)
        rows.append(idx[ok]); cols.append(j2[ok]); w.append(wt[ok])
    rows, cols, w = map(np.concatenate, (rows, cols, w))
    n = ny * nx
    return rows, cols, w, n, idx, wet


def axis_points(step_km=5.0):
    pts, s = [], [0.0]
    for (a1, o1), (a2, o2) in zip(AXIS[:-1], AXIS[1:]):
        L = hav(a1, o1, a2, o2)
        k = max(1, int(L / (step_km * 1e3)))
        for t in np.arange(k) / k:
            pts.append((a1 + t * (a2 - a1), o1 + t * (o2 - o1)))
    pts.append(AXIS[-1])
    pts = np.array(pts)
    seg = hav(pts[:-1, 0], pts[:-1, 1], pts[1:, 0], pts[1:, 1])
    s = np.concatenate([[0], np.cumsum(seg)])
    # along-strike coordinate of the epicentre's nearest axis point
    k0 = np.argmin(hav(pts[:, 0], pts[:, 1], *EPI))
    return pts, s - s[k0]


def source_times(lat, lon, wet, kind, lat_max=14.5, vr=2.5e3, width=60e3,
                 lat_break=None, vr_north=None):
    """Return dict cell -> start time (s after origin). Optional two-speed
    rupture: vr up to lat_break, vr_north beyond it."""
    LA, LO = np.meshgrid(lat, lon, indexing="ij")
    if kind == "point":
        d = hav(LA, LO, *EPI)
        m = wet & (d < 25e3)
        return {int(c): 0.0 for c in np.flatnonzero(m)}
    pts, s = axis_points()
    keep = pts[:, 0] <= lat_max
    pts, s = pts[keep], s[keep]
    tt = np.abs(s) / vr if vr else 0 * s
    if lat_break is not None:
        kb = np.argmin(np.abs(pts[:, 0] - lat_break))
        north = s > s[kb]
        tt = np.where(north, s[kb] / vr + (s - s[kb]) / vr_north, tt)
    out = {}
    box = (LA > pts[:, 0].min() - 1.5) & (LA < pts[:, 0].max() + 1.5) & \
          (LO > pts[:, 1].min() - 2) & (LO < pts[:, 1].max() + 2) & wet
    for c in np.flatnonzero(box):
        la, lo = LA.flat[c], LO.flat[c]
        d = hav(la, lo, pts[:, 0], pts[:, 1])
        k = np.argmin(d)
        if d[k] < width:
            out[int(c)] = float(tt[k])
    return out


def solve(graph, srcs):
    rows, cols, w, n, idx, wet = graph
    # super-source node n with edges to source cells weighted by start time
    sc = np.array(list(srcs.keys())); st = np.array(list(srcs.values()))
    r = np.concatenate([rows, cols, np.full(len(sc), n)])
    c = np.concatenate([cols, rows, sc])
    ww = np.concatenate([w, w, st + 1e-9])
    A = coo_matrix((ww, (r, c)), shape=(n + 1, n + 1)).tocsr()
    t = dijkstra(A, directed=True, indices=n)
    return t[:n].reshape(idx.shape)


def station_time(T, lat, lon, wet, la, lo):
    """Travel time at the reachable wet cell nearest the gauge, and its distance."""
    LA, LO = np.meshgrid(lat, lon, indexing="ij")
    d = np.where(wet & np.isfinite(T), hav(LA, LO, la, lo), np.inf)
    c = np.argmin(d)
    return T.flat[c], d.flat[c]


def shelf_edge(T, lat, lon, depth, la, lo, hedge=200.0):
    """Travel time at the cell of depth >= hedge nearest the gauge, and the
    remaining distance (m) from it to the gauge."""
    LA, LO = np.meshgrid(lat, lon, indexing="ij")
    d = np.where((depth >= hedge) & np.isfinite(T), hav(LA, LO, la, lo), np.inf)
    c = np.argmin(d)
    return T.flat[c], d.flat[c]


def obs_tt(hhmm):
    s = int(hhmm[:2]) * 3600 + int(hhmm[2:]) * 60
    return s - T0


def run(lat, lon, depth, g, kw, hedge=200.0):
    wet = g[5]
    T = solve(g, source_times(lat, lon, wet, **kw))
    out = {}
    for k, (la, lo, hhmm) in STATIONS.items():
        te, d = shelf_edge(T, lat, lon, depth, la, lo, hedge)
        r = obs_tt(hhmm) - te                     # time left for the last leg
        h = (d / r) ** 2 / G if r > 0 else np.nan  # implied mean depth of it
        out[k] = (te, d, r, h)
    return T, out


def tradeoff():
    """Bay of Bengal gauges: misfit of 'left' against a linear-slope shelf leg
    (t = 2 L / sqrt(g*200)) for northern extent x rupture speed."""
    lat, lon, z = load_grid()
    depth = -z
    g = build_graph(lat, lon, depth, 20.0)
    bay = ["Paradip", "Visakhapatnam", "Chennai"]
    lats = [9, 10, 11, 12, 13, 14.5]
    vrs = [0.7e3, 1.0e3, 1.7e3, 2.5e3, 0]
    print("\nBay of Bengal: (left - linear-slope leg) in min, Paradip/Vizag/Chennai; "
          "rms in []")
    print("lat_max " + " ".join(f"{('inst' if v == 0 else f'vr {v/1e3:g}'):>22s}" for v in vrs))
    for m in lats:
        cells = []
        for v in vrs:
            out = run(lat, lon, depth, g, dict(kind="strip", lat_max=m, vr=v))[1]
            r = [(out[k][2] - 2 * out[k][1] / np.sqrt(G * 200)) / 60 for k in bay]
            cells.append("/".join(f"{x:+.0f}" for x in r) + f" [{np.sqrt(np.mean(np.square(r))):.0f}]")
        print(f"{m:6g}N " + " ".join(f"{c:>22s}" for c in cells))



def two_speed():
    """vr = 2.5 km/s to 8N (what the Maldives/Sri Lanka want), then slower."""
    lat, lon, z = load_grid()
    depth = -z
    g = build_graph(lat, lon, depth, 20.0)
    ks = ["Paradip", "Visakhapatnam", "Chennai", "Colombo", "Male", "Gan", "Diego Garcia"]
    print("\ntwo-speed rupture, 2.5 km/s to 8N then vr_north, to 14.5N: "
          "(left - linear-slope leg) min")
    print("vr_north " + " ".join(f"{k[:6]:>7s}" for k in ks) + "   bay rms")
    for vn in (2.5e3, 2.0e3, 1.5e3, 1.0e3, 0.7e3):
        o = run(lat, lon, depth, g, dict(kind="strip", lat_max=14.5, vr=2.5e3,
                                         lat_break=8.0, vr_north=vn))[1]
        r = [(o[k][2] - 2 * o[k][1] / np.sqrt(G * 200)) / 60 for k in ks]
        print(f"{vn/1e3:6.1f}   " + " ".join(f"{x:+7.0f}" for x in r) +
              f"   {np.sqrt(np.mean(np.square(r[:3]))):5.0f}")


if __name__ == "__main__":
    lat, lon, z = load_grid()
    depth = -z
    g = build_graph(lat, lon, depth, 20.0)
    print(f"grid {depth.shape}; edge = first cell >= 200 m nearest the gauge")
    cases = [("point", dict(kind="point"))] + \
            [(f"{m:g}N v2.5", dict(kind="strip", lat_max=m)) for m in (7, 9, 10, 11, 12, 13, 14.5)] + \
            [("14.5N inst", dict(kind="strip", lat_max=14.5, vr=0)),
             ("14.5N v1.5", dict(kind="strip", lat_max=14.5, vr=1.5e3)),
             ("14.5N v1.0", dict(kind="strip", lat_max=14.5, vr=1.0e3))]
    RES = {n: run(lat, lon, depth, g, kw)[1] for n, kw in cases}
    print("\nleft = observed - model time at the shelf edge (min); "
          "h = implied mean depth of the last leg (m)")
    print(f"{'station':13s} {'leg km':>6s} {'obs h':>5s} " + " ".join(f"{n:>10s}" for n, _ in cases))
    for k in STATIONS:
        d = RES["point"][k][1] / 1e3
        o = obs_tt(STATIONS[k][2]) / 3600
        cells = []
        for n, _ in cases:
            te, dd, r, h = RES[n][k]
            cells.append(f"{r/60:6.0f}" + (f"/{h:<3.0f}" if np.isfinite(h) and h < 999 else "/ - "))
        print(f"{k:13s} {d:6.0f} {o:5.2f} " + " ".join(f"{c:>10s}" for c in cells))

    tradeoff()
    two_speed()
