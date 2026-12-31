"""Edison's copper: tree distribution vs feeder-and-main (notes/42).

Exact minimum copper for a radial (tree) network with a cap D on the voltage
drop to every lamp, by a recursion:
    min copper of a subtree, all drops <= D, = K / D (homogeneous of degree -1)
    edge (length l, current I) in front of a subtree K_c:
        min_d  rho l^2 I / d + K_c / (D - d)  =  (sqrt(rho l^2 I) + sqrt(K_c))^2 / D
    children are independent given D, so K_node = sum over child edges.
Leaves have K = 0. Units below: rho = 1, lamp current 1, lengths in segment units;
only ratios are reported, plus one absolute illustration at the end.
"""
import math
from collections import deque

def grid(n, m, sub=None):
    """Street grid of n x n blocks, each street edge cut into m segments.
    Returns adjacency dict over nodes (x, y) in segment units, 0..n*m.
    Nodes on street lines only. If sub=(x0,y0,x1,y1), restrict to that box."""
    N = n * m
    adj = {}
    def add(a, b):
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    for i in range(N + 1):
        for j in range(N + 1):
            if i % m and j % m:
                continue  # interior of a block
            for (di, dj) in ((1, 0), (0, 1)):
                a, b = (i, j), (i + di, j + dj)
                if b[0] > N or b[1] > N:
                    continue
                # edge must lie on a street line
                if di and j % m:
                    continue
                if dj and i % m:
                    continue
                if sub:
                    x0, y0, x1, y1 = sub
                    if not (x0 <= a[0] <= x1 and y0 <= a[1] <= y1 and
                            x0 <= b[0] <= x1 and y0 <= b[1] <= y1):
                        continue
                    # do not run mains along the shared boundary twice:
                    # boundary streets go to the box on their low side
                add(a, b)
    return adj

def bfs_tree(adj, root):
    par = {root: None}; order = [root]; q = deque([root])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in par:
                par[v] = u; order.append(v); q.append(v)
    return par, order

def tree_K(adj, root, load):
    """K (copper * drop) for a BFS tree from root; load[node] = lamp current at node.
    Also returns total current and I^2 R loss coefficient at drop D=1 (loss = L/D)."""
    par, order = bfs_tree(adj, root)
    I = {v: load.get(v, 0.0) for v in order}
    for v in reversed(order[1:]):
        I[par[v]] += I[v]
    K = {v: 0.0 for v in order}
    # edge drops at D=1 for loss computation: d_e = sqrt(a)/(sqrt a + sqrt Kc) * D_avail
    for v in reversed(order[1:]):
        a = I[v]  # rho * l^2 * I with l = 1 segment
        K[par[v]] += (math.sqrt(a) + math.sqrt(K[v])) ** 2
    # recover drops top-down to get resistive loss sum I_e * d_e
    avail = {root: 1.0}; loss = 0.0
    for v in order[1:]:
        u = par[v]; a = I[v]
        d = avail[u] * math.sqrt(a) / (math.sqrt(a) + math.sqrt(K[v])) if a > 0 else 0.0
        avail[v] = avail[u] - d
        loss += I[v] * d  # power lost on edge = I * drop (in units of V)
    return K[root], I[root], loss, min(avail.values())

def lamp_load(adj):
    # one unit of lamps per segment, put half at each end node
    load = {}
    for u in adj:
        for v in adj[u]:
            if u < v:
                load[u] = load.get(u, 0) + 0.5; load[v] = load.get(v, 0) + 0.5
    return load

def line_check():
    """Uniformly loaded straight main, fed at an end vs at the centre (patent 264,642:
    drop from the centre 'only about one-fourth')."""
    L = 400
    adj = {}
    for i in range(L):
        adj.setdefault(i, []).append(i + 1); adj.setdefault(i + 1, []).append(i)
    load = lamp_load(adj)
    K_end, *_ = tree_K(adj, 0, load)
    K_mid, *_ = tree_K(adj, L // 2, load)
    # uniform (untapered) wire: drop end-fed = I_tot L / (2A); centre-fed: 1/4 of that
    print("Straight uniformly loaded main, L=%d segments" % L)
    print("  same uniform wire: centre-fed drop / end-fed drop = 1/4 exactly")
    print("  optimal taper, same drop cap: copper centre/end = %.4f" % (K_mid / K_end))
    # tapered vs uniform, end fed: uniform copper = L * A, A = I L/(2D) -> K_unif = L^2*L/2
    K_unif = L * (L * L / 2)
    print("  end-fed: tapered/uniform copper = %.4f (continuum 8/9 = %.4f)" % (K_end / K_unif, 8 / 9))

def district(n, m, k, Dm=0.05, Df=0.15):
    """n x n blocks, k x k sub-districts (n divisible by k), station at centre."""
    N = n * m
    full = grid(n, m)
    load = lamp_load(full)
    c = (N // 2, N // 2)
    Kt, Itot, losst, _ = tree_K(full, c, load)
    tree_cu = Kt / Dm
    # loss fraction: drops scale with D, currents fixed -> loss = D * losst ; power = Itot * 1
    tree_loss_frac = Dm * losst / Itot
    # feeder-and-main
    s = N // k
    mains_cu = 0.0; feed_cu = 0.0; mains_loss = 0.0; feed_loss = 0.0
    seen = set()
    for bx in range(k):
        for by in range(k):
            x0, y0 = bx * s, by * s
            box = (x0, y0, x0 + s, y0 + s)
            sub = grid(n, m, sub=box)
            # assign each segment to exactly one box (boundary streets shared): drop dups
            for u in list(sub):
                sub[u] = [v for v in sub[u] if (min(u, v), max(u, v)) not in seen]
            for u in sub:
                for v in sub[u]:
                    seen.add((min(u, v), max(u, v)))
            sub = {u: vs for u, vs in sub.items() if vs}
            # rebuild symmetric adjacency
            sym = {}
            for u, vs in sub.items():
                for v in vs:
                    sym.setdefault(u, set()).add(v); sym.setdefault(v, set()).add(u)
            sym = {u: list(vs) for u, vs in sym.items()}
            ld = lamp_load(sym)
            cc = (x0 + s // 2, y0 + s // 2)
            # centre of box may lie inside a block if s/m odd; snap to nearest street node
            if cc not in sym:
                cc = min(sym, key=lambda p: abs(p[0] - cc[0]) + abs(p[1] - cc[1]))
            # mains in one box can be disconnected only if box edges were all taken; check
            par, order = bfs_tree(sym, cc)
            assert len(order) == len(sym), "box mains disconnected"
            K, I, ls, _ = tree_K(sym, cc, ld)
            mains_cu += K / Dm; mains_loss += Dm * ls
            l = abs(cc[0] - c[0]) + abs(cc[1] - c[1])
            if l:
                feed_cu += l * l * I / Df; feed_loss += I * Df
            # feeder of zero length (box contains station): nothing
    fm_cu = mains_cu + feed_cu
    return dict(Itot=Itot, tree_cu=tree_cu, tree_loss=tree_loss_frac,
                tree20_cu=Kt / (Dm + Df), mains_cu=mains_cu, feed_cu=feed_cu, fm_cu=fm_cu,
                fm_loss=(mains_loss + feed_loss) / Itot)

if __name__ == "__main__":
    line_check()
    print()
    print("Square district, station at centre, mains drop cap 5%, feeders 15%")
    print(" n blocks  m seg/blk  k  | tree5  | tree20/tree5 | F&M/tree5 (mains, feeders) | loss tree5, F&M")
    for (n, m, k) in [(6, 6, 3), (10, 4, 5), (10, 6, 5), (12, 4, 3), (12, 4, 6), (14, 4, 7), (20, 2, 5), (20, 2, 10)]:
        r = district(n, m, k)
        t = r["tree_cu"]
        print(" %3d  %3d  %3d | %.3e | %.3f | %.3f (%.3f, %.3f) | %.3f, %.3f" % (
            n, m, k, t, r["tree20_cu"] / t, r["fm_cu"] / t, r["mains_cu"] / t, r["feed_cu"] / t,
            r["tree_loss"], r["fm_loss"]))
    # absolute illustration: 1 km square, 10 x 10 blocks, 10,000 lamps of 100 W at 110 V
    print()
    n, m, k = 10, 6, 5
    r = district(n, m, k)
    seg = 1000.0 / (n * m)            # m per segment
    lamps = 10000; P = 100.0; V = 110.0
    i_seg = lamps * (P / V) / r["Itot"]   # amps per unit of load
    rho = 1.72e-8 / 0.95             # ohm m, 1880s copper ~95% IACS (assumed)
    def tonnes(K_units):              # K_units = copper volume in units seg^3 * i / (rho=1, D frac)
        vol = K_units * rho * seg ** 3 * i_seg / V   # m^3 (D was a fraction of V)
        return vol * 8960 / 1000
    print("Illustration: 1 km square, 100 m blocks, 10,000 x 100 W lamps at 110 V, station at centre")
    print("  tree 5%%: %.0f t   F&M (5%%+15%%, 2x2-block sub-districts): %.0f t" % (
        tonnes(r["tree_cu"]), tonnes(r["fm_cu"])))
    for R in (1.0, 10.0, 121.0):
        # same lamps at voltage sqrt(P R): copper scales as 1/V^2
        Vr = math.sqrt(P * R)
        print("  lamp resistance %5.0f ohm (%.0f V): tree 5%% copper %.0f t" % (
            R, Vr, tonnes(r["tree_cu"]) * (V / Vr) ** 2))
    # three-wire at 2V across the outers, same loss/drop fraction per lamp
    print()
    for nf in (1.0, 0.5):
        print("  three-wire, neutral %.1f x outer: copper %.4f of two-wire (saving %.1f%%)" % (
            nf, (2 + nf) / 2 / 4, 100 * (1 - (2 + nf) / 8)))
