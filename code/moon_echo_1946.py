"""Moon radar echoes of 1946: Project Diana (10 Jan, Belmar NJ) and Zoltan Bay (6 Feb, Budapest).

Radar-equation budgets with modern lunar and sky-noise numbers, against the
published 1946 figures (Clark, 'How Diana touched the Moon', IEEE Spectrum 1993;
Bay, Hung. Acta Phys. 1947, OCR copy on ethw.org). See notes/45.
Run: python3 code/moon_echo_1946.py
"""
import numpy as np
import astropy.units as u
from astropy.time import Time
from astropy.coordinates import EarthLocation, get_body, AltAz, GCRS, CartesianRepresentation
import warnings
warnings.filterwarnings("ignore")

c = 299792458.0
k = 1.380649e-23
a_moon = 1.7374e6
db = lambda x: 10 * np.log10(x)


def radar_ratio(G, lam, sigma, R):
    """Pr/Pt, monostatic, same antenna both ways."""
    return G**2 * lam**2 * sigma / ((4 * np.pi) ** 3 * R**4)


def moon_track(lat, lon, t0, hours, step_min=5):
    loc = EarthLocation(lat=lat * u.deg, lon=lon * u.deg, height=10 * u.m)
    ts = t0 + np.arange(0, hours * 60 + step_min, step_min) * u.min
    m = get_body("moon", ts, loc)
    aa = m.transform_to(AltAz(obstime=ts, location=loc))
    # topocentric range and range rate (finite difference)
    # get_body(..., location) already returns a topocentric GCRS vector (obsgeoloc set)
    d = m.distance.to(u.m).value
    rdot = np.gradient(d, step_min * 60.0)
    return ts, aa.alt.deg, aa.az.deg, d, rdot, m, loc


def libration_rate(m, loc, ts):
    """Apparent angular rate of the line of sight relative to the Moon's body (rad/s).
    Moon body: uniform rotation 2pi/27.3217 d about the ecliptic-ish pole (1.54 deg tilt
    ignored). LOS rate from the topocentric vector. Only the component perpendicular
    to the LOS broadens the echo spectrum."""
    r = m.cartesian.xyz.to(u.m).value  # topocentric already
    dt = (ts[1] - ts[0]).to(u.s).value
    rhat = r / np.linalg.norm(r, axis=0)
    drhat = np.gradient(rhat, dt, axis=1)
    w_los = np.cross(rhat.T, drhat.T)  # angular velocity of LOS, rad/s
    eps = np.radians(23.44)
    pole = np.array([0, -np.sin(eps), np.cos(eps)])  # ecliptic pole in equatorial coords
    w_rot = 2 * np.pi / (27.321661 * 86400) * pole
    w_rel = w_los - w_rot
    # perpendicular to LOS
    w_perp = w_rel - (np.sum(w_rel * rhat.T, axis=1))[:, None] * rhat.T
    return np.linalg.norm(w_perp, axis=1)


def main():
    print("=== 1. Diana's own budget (Clark 1993: path attenuation 198.7 dB, capability 214 dB) ===")
    f_d = 111.5e6
    lam_d = c / f_d
    G_d = 250.0
    R_mean = 3.844e8
    A = (40 * 0.3048) ** 2
    print(f"lambda {lam_d:.3f} m; 40x40 ft aperture gain 4piA/lam^2 = {4*np.pi*A/lam_d**2:.0f} (quoted 250)")
    for name, s in [("smooth conducting sphere pi a^2", np.pi * a_moon**2),
                    ("modern VHF sigma 0.07 pi a^2", 0.07 * np.pi * a_moon**2)]:
        L = -db(radar_ratio(G_d, lam_d, s, R_mean))
        print(f"  {name:32s}: path loss incl. gains {L:6.1f} dB")
    need = 10 ** (-198.7 / 10) / radar_ratio(G_d, lam_d, np.pi * a_moon**2, R_mean)
    print(f"  198.7 dB implies sigma = {need:.3f} pi a^2 (at mean distance, G=250 each way)")
    for R in [3.564e8, 3.844e8, 4.067e8]:
        nd = 10 ** (-198.7 / 10) / radar_ratio(G_d, lam_d, np.pi * a_moon**2, R)
        print(f"     at R={R/1e3:.0f} km: {nd:.3f} pi a^2")
    # smooth dielectric sphere reflectivity -> epsilon
    rho = need
    sq = (1 + np.sqrt(rho)) / (1 - np.sqrt(rho))
    print(f"  as a smooth dielectric sphere: Fresnel rho={rho:.3f} -> eps = {sq**2:.2f}")
    print("  without antenna gains: G^2 = %.1f dB, so isotropic path loss %.1f dB" % (2 * db(G_d), 198.7 + 2 * db(G_d)))

    print("\n  Capability 214 dB: minimum detectable Pr = Pt - 214 dB")
    for Pt in [3e3, 15e3]:
        Pmin = db(Pt) - 214
        for B in [20, 50]:
            Tsys = 10 ** (Pmin / 10) / (k * B)
            print(f"    Pt {Pt/1e3:4.0f} kW, B {B:2d} Hz: Pmin {Pmin:6.1f} dBW = kTB with T = {Tsys:8.0f} K "
                  f"(i.e. noise figure {db(Tsys/290+1):.1f} dB at SNR 0 dB, T0=290 ignoring sky)")

    print("\n=== 2. Geometry on the day ===")
    # Camp Evans, Wall Township NJ ; first echo 11:58 EST = 16:58 UTC
    t_d = Time("1946-01-10 16:58:00", scale="utc")
    ts, alt, az, d, rdot, m, loc = moon_track(40.183, -74.063, Time("1946-01-10 10:00", scale="utc"), 14)
    i = np.argmin(np.abs((ts - t_d).to(u.min).value))
    gal = m[i].transform_to("galactic")
    print(f"Diana 10 Jan 16:58 UTC: Moon alt {alt[i]:.1f}, az {az[i]:.1f}, range {d[i]/1e3:.0f} km, "
          f"range rate {rdot[i]:+.0f} m/s, Doppler {-2*rdot[i]/lam_d:+.0f} Hz, gal l={gal.l.deg:.0f} b={gal.b.deg:.0f}")
    up = alt > 0
    print(f"  10-24 UTC window: Doppler range {(-2*rdot[up]/lam_d).min():+.0f} .. {(-2*rdot[up]/lam_d).max():+.0f} Hz "
          f"(quoted max 327 Hz)")
    # max possible at 40 N for any declination
    vrot = 7.2921159e-5 * 6.378e6 * np.cos(np.radians(40.18))
    print(f"  Earth-rotation limit at 40.2N, dec 0: 2v/lam = {2*vrot/lam_d:.0f} Hz; equator {2*7.2921e-5*6.378e6/lam_d:.0f} Hz; "
          f"plus max lunar orbital |rdot|~75 m/s -> {2*75/lam_d:.0f} Hz")
    lib = libration_rate(m, loc, ts)
    Bspread = 4 * lib * a_moon / lam_d
    print(f"  libration rate at the time {lib[i]*1e7:.2f}e-7 rad/s -> limb-to-limb echo spread {Bspread[i]:.2f} Hz, "
          f"fade time ~1/B = {1/Bspread[i]:.2f} s (pulse spacing 5 s)")
    Rd = d[i]

    # Bay: Ujpest (Tungsram), 6 Feb 1946; time of the run unknown -> show Moon track
    tb0 = Time("1946-02-06 00:00", scale="utc")
    tsb, altb, azb, db_, rdotb, mb, locb = moon_track(47.56, 19.09, tb0, 24, 10)
    upb = altb > 0
    print(f"Bay 6 Feb: Moon up {tsb[upb][0].iso[11:16]}-{tsb[upb][-1].iso[11:16]} UTC, max alt {altb.max():.0f}, "
          f"range {db_[upb].min()/1e3:.0f}-{db_[upb].max()/1e3:.0f} km")
    Rb = np.median(db_[upb])
    libb = libration_rate(mb, locb, tsb)
    lam_b = c / 120e6
    print(f"  Doppler range {(-2*rdotb[upb]/lam_b).min():+.0f} .. {(-2*rdotb[upb]/lam_b).max():+.0f} Hz at 120 MHz; "
          f"echo spread {np.median(4*libb[upb]*a_moon/lam_b):.2f} Hz")

    print("\n=== 3. Diana per-pulse SNR with modern numbers ===")
    # sky: cold-sky galactic background T ~ 60 lam^2.55 K (high latitude); plane several x.
    Tcold = 60 * lam_d**2.55
    print(f"  galactic background at 111.5 MHz: cold sky ~{Tcold:.0f} K; Moon itself ~230 K over 0.3% of beam (negligible)")
    tau = 0.25
    for sig_f in [0.05, 0.07, 0.12]:
        for Pt in [3e3, 15e3]:
            Pr = Pt * radar_ratio(G_d, lam_d, sig_f * np.pi * a_moon**2, Rd)
            row = []
            for Tsys in [1000, 2000, 4000]:
                snr50 = Pr / (k * Tsys * 50)
                row.append(f"T{Tsys}: {db(snr50):+5.1f}")
            snr_m = Pr * tau / (k * 2000)
            print(f"  sigma {sig_f:.2f} pi a^2, Pt {Pt/1e3:2.0f} kW: Pr {db(Pr):6.1f} dBW; SNR in 50 Hz  "
                  + ", ".join(row) + f" dB;  matched (E/N0, T2000) {db(snr_m):+5.1f} dB")
    print("  ground-reflection lobing at low elevation: up to +12 dB two-way at a lobe peak (field x2 each way), "
          "Clark: 'might add 6 to 8 dB'")

    # Rayleigh fading: probability a pulse falls below threshold
    print("\n  Rayleigh fading (echo spread >> 1/pulse spacing, so pulses independent):")
    for mean_db in [3, 6, 10, 15]:
        mean = 10 ** (mean_db / 10)
        thr = 10 ** (3 / 10)  # need ~3 dB over noise to see on an A-scope by eye (assumed)
        p_lost = 1 - np.exp(-thr / mean)
        print(f"    mean SNR {mean_db:2d} dB: P(pulse below 3 dB) = {p_lost:.2f}")

    print("\n=== 4. Bay's numbers ===")
    G_b = 81.0  # 'field intensity increased 9x'
    A_b = 8 * 6
    print(f"  8x6 m reflector aperture gain 4piA/lam^2 = {4*np.pi*A_b/lam_b**2:.0f}; Bay's field x9 -> power gain {G_b:.0f}")
    B_b = 2e5
    tau_b = 0.06
    nu = 3.0
    for sig_f in [0.07, 1.0]:
        Pr = 3e3 * radar_ratio(G_b, lam_b, sig_f * np.pi * a_moon**2, Rb)
        s_rx = Pr / (k * nu * 290 * B_b)
        s_sky = Pr / (k * (nu * 290 + 60 * lam_b**2.55 + 300) * B_b)
        print(f"  sigma {sig_f:.2f} pi a^2: Pr {db(Pr):.1f} dBW; S/N in 200 kHz, receiver only (nu=3) {s_rx:.2e}; "
              f"with sky+ground {s_sky:.2e}")
    # Bay's eta1 = 3.9e-4 with G=1? eta2 = 3.14e-2 = 80.5 x eta1 -> eta is power, gain applied once
    print("  Bay's chain (OCR): eta1 3.9e-4 -> eta2 3.14e-2 (x80.5 = one factor of his gain 81); "
          "eta3 1e-3 = eta2^2 (square-law detection)")
    # reverse: what eta1 would be with isotropic antennas both ways and one G applied?
    for sig_f in [0.07, 0.1, 0.2, 1.0]:
        Pr1 = 3e3 * radar_ratio(np.sqrt(G_b), lam_b, sig_f * np.pi * a_moon**2, Rb)  # G once
        print(f"    G applied once, sigma {sig_f:.2f}: S/N in 200 kHz (nu=3) = {Pr1/(k*nu*290*B_b):.2e}")

    # detection statistics
    print("\n  What the wide band costs (T = nu*290 + sky ~ 2000 K, sigma 0.07):")
    Tb = 2000
    Pr = 3e3 * radar_ratio(G_b, lam_b, 0.07 * np.pi * a_moon**2, Rb)
    rho = Pr / (k * Tb * B_b)
    EN0 = Pr * tau_b / (k * Tb)
    print(f"    predetection S/N rho = {rho:.1e}; matched-filter E/N0 per pulse = {EN0:.1f} ({db(EN0):+.1f} dB)")
    # square-law + boxcar over pulse: deflection per pulse = rho*sqrt(B tau)
    defl = rho * np.sqrt(B_b * tau_b)
    print(f"    square law + 0.06 s boxcar: deflection per pulse {defl:.3f} sigma; x sqrt(1000) = {defl*np.sqrt(1000):.2f} sigma")
    print(f"    i.e. the wide band wastes sqrt(B tau) = {np.sqrt(B_b*tau_b):.0f} in amplitude; "
          f"pulses needed for 3 sigma: {(3/defl)**2:.0f}")
    print(f"    with Diana's antenna gain (250) instead: {defl*250**2/G_b**2*np.sqrt(1000):.1f} sigma after 1000")
    # Bay's 4% after 60 s: coulometer fluctuation if post-detection band 3-50 Hz
    for bpost in [20, 47]:
        print(f"    relative noise of a 60 s integral of detector output in {bpost} Hz: "
              f"{1/np.sqrt(2*bpost*60)*100:.1f}%  -> 4% = {4/(100/np.sqrt(2*bpost*60)):.1f} sigma")
    print(f"    square-law DC shift for 4%: rho = 0.04 = {0.04/rho:.0f} x the budget's rho")


if __name__ == "__main__":
    main()
