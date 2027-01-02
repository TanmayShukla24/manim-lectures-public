from common import *
from common import cont


def fitw(m, w):
    m.scale_to_fit_width(min(m.width, w))
    return m


def TT(s, x, y, col=GREY_B, fs=21, w=12.4):
    m = Tx(s, fs, col)
    if m.width > w and fs * w / m.width < 20.2 and "\n" not in s:
        # shrinking would go under the 20 point minimum: break into two lines instead
        words = s.split(" ")
        k = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(s) / 2))
        m = Tx(" ".join(words[:k]) + "\n" + " ".join(words[k:]), fs, col)
    return fitw(m, w).move_to(P2(x, y))


def EQ(s, y, fs=34, x=0.0, w=12.4):
    return fitw(M(s, fs), w).move_to(P2(x, y))


def col(*items, buff=0.2):
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def cardsrow(items, w=2.5, h=1.1, fs=20, buff=0.25):
    return VGroup(*[card(t, c, w=w, h=h, fs=fs) for t, c in items]).arrange(RIGHT, buff=buff)


def axes(xr, yr, w, h, pos, c=GREY_B):
    return Axes(x_range=xr, y_range=yr, x_length=w, y_length=h, tips=False, axis_config={"color": c, "stroke_width": 2}).move_to(pos)


def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


def ridge(X, y, lam):
    return np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ y)


def soft(z, t):
    return np.sign(z) * np.maximum(np.abs(z) - t, 0)


def lasso_cd(X, y, lam, iters=300, th0=None, l2=0.0):
    d = X.shape[1]
    th = np.zeros(d) if th0 is None else th0.copy()
    cj = (X ** 2).sum(0)
    r = y - X @ th
    for _ in range(iters):
        for j in range(d):
            r += X[:, j] * th[j]
            th[j] = soft(X[:, j] @ r, lam / 2) / (cj[j] + l2)
            r -= X[:, j] * th[j]
    return th


def preview_data():
    R = np.random.RandomState(11)
    n = 40
    x1 = R.normal(0, 1, n)
    X = np.c_[x1, x1 + 0.06 * R.normal(0, 1, n)]
    sg = 0.5
    y = X @ np.array([1.0, 1.0]) + sg * R.normal(0, 1, n)
    bo, br = [], []
    for _ in range(80):
        yk = X @ np.array([1.0, 1.0]) + sg * R.normal(0, 1, n)
        bo.append(ols(X, yk))
        br.append(ridge(X, yk, 3.0))
    return dict(X=X, y=y, sg=sg, bo=np.array(bo), br=np.array(br))


# two-weight example used by the geometry scenes
H2 = np.array([[1.0, 0.7], [0.7, 1.0]])
TO = np.array([2.2, 0.5])


def Q2(t):
    d = np.array(t) - TO
    return float(d @ H2 @ d)


def ridge2(mu):
    return np.linalg.solve(H2 + mu * np.eye(2), H2 @ TO)


def lasso2(lam):
    th = np.zeros(2)
    for _ in range(800):
        for j in range(2):
            k = 1 - j
            r = H2[j, j] * TO[j] + H2[j, k] * (TO[k] - th[k])
            th[j] = soft(r, lam / 2) / H2[j, j]
    return th


def contour2(c, c0, k, colour, w=3):
    ev, V = np.linalg.eigh(H2)
    pts = []
    for t in np.linspace(0, TAU, 120):
        d = np.sqrt(c) * V @ (np.array([np.cos(t), np.sin(t)]) / np.sqrt(ev))
        pts.append(c0 + k * np.array([TO[0] + d[0], TO[1] + d[1], 0]))
    m = VMobject(color=colour, stroke_width=w)
    m.set_points_smoothly(pts + [pts[0]])
    return m


def pp(c0, k, th):
    return c0 + k * np.array([th[0], th[1], 0.0])


def theta_axes(c0, k, xr=(-1.8, 3.2), yr=(-1.6, 1.8)):
    g = VGroup(Line(pp(c0, k, (xr[0], 0)), pp(c0, k, (xr[1], 0)), color=GREY_B, stroke_width=2),
               Line(pp(c0, k, (0, yr[0])), pp(c0, k, (0, yr[1])), color=GREY_B, stroke_width=2))
    g.add(Tx("\u03b8\u2081", 20).next_to(pp(c0, k, (xr[1], 0)), DOWN, buff=0.1),
          Tx("\u03b8\u2082", 20).next_to(pp(c0, k, (0, yr[1])), RIGHT, buff=0.1))
    return g


def surf(fn, colour, u=(-1, 1), v=(-1, 1), res=(14, 14), op=0.45, sw=0.6):
    return Surface(fn, u_range=list(u), v_range=list(v), resolution=res, checkerboard_colors=False,
                   fill_color=colour, fill_opacity=op, stroke_color=colour, stroke_width=sw)


def axes3(L=2.2, c=GREY_B):
    return VGroup(*[Line(-L * d, L * d, color=c, stroke_width=2) for d in (RIGHT, UP, OUT)])


# ----- cross-validation data and helpers (from the first version of ML12) -----
from numpy.polynomial import Polynomial as Poly


def cvdata(n=60, d=30, sg=3.0, seed=21):
    R = np.random.RandomState(seed)
    C = np.array([[0.6 ** abs(i - j) for j in range(d)] for i in range(d)])
    th = R.normal(0, 0.5, d)
    X = R.multivariate_normal(np.zeros(d), C, n)
    y = X @ th + sg * R.normal(size=n)
    R2 = np.random.RandomState(seed + 1)
    Xt = R2.multivariate_normal(np.zeros(d), C, 5000)
    yt = Xt @ th + sg * R2.normal(size=5000)
    return X, y, Xt, yt


def kfold_idx(n, k, seed=0):
    return np.array_split(np.random.RandomState(seed).permutation(n), k)


def cv_ridge(X, y, lam, k=10, seed=0):
    f = kfold_idx(len(y), k, seed)
    m = []
    for j in range(k):
        va = f[j]
        tr = np.concatenate([f[i] for i in range(k) if i != j])
        b = ridge(X[tr], y[tr], lam)
        m.append(np.mean((y[va] - X[va] @ b) ** 2))
    return float(np.mean(m)), float(np.std(m) / np.sqrt(k))


def bars(vals, cols, names, cx, base, scale, gap, fmt="%.2f", w=1.2, fs=20):
    """Bar chart with value and name labels; negative bars hang below the base line."""
    n = len(vals)
    xs = [cx + (i - (n - 1) / 2) * gap for i in range(n)]
    g = VGroup(Line(P2(xs[0] - gap * 0.6, base), P2(xs[-1] + gap * 0.6, base), color=GREY_B, stroke_width=2))
    low = base - max(0, -min(vals)) * scale - 0.75
    for x, v, c, nm in zip(xs, vals, cols, names):
        r = Rectangle(width=w, height=max(abs(v) * scale, 0.03), color=c, fill_opacity=0.85, stroke_width=0)
        r.move_to(P2(x, base), aligned_edge=DOWN if v >= 0 else UP)
        g.add(VGroup(r, Tx(fmt % v, fs, WHITE).next_to(r, UP if v >= 0 else DOWN, buff=0.08), Tx(nm, fs, c).move_to(P2(x, low))))
    return g


def fit_err(x, y, xt, yt, deg):
    p = Poly.fit(x, y, deg)
    return p, float(np.mean((p(x) - y) ** 2)), float(np.mean((p(xt) - yt) ** 2))


def leak_expt(inside, n=50, d=1000, kf=5, top=10, seed=3):
    R = np.random.RandomState(seed)
    X = R.normal(size=(n, d))
    y = R.normal(size=n)
    f = kfold_idx(n, kf, seed)
    sse = 0.0
    sel = np.argsort(-np.abs((X - X.mean(0)).T @ (y - y.mean())))[:top]
    for j in range(kf):
        va = f[j]
        tr = np.concatenate([f[i] for i in range(kf) if i != j])
        if inside:
            Xa = X[tr]
            sel = np.argsort(-np.abs((Xa - Xa.mean(0)).T @ (y[tr] - y[tr].mean())))[:top]
        b = ols(np.c_[np.ones(len(tr)), X[tr][:, sel]], y[tr])
        sse += np.sum((y[va] - np.c_[np.ones(len(va)), X[va][:, sel]] @ b) ** 2)
    return float(1 - sse / np.sum((y - y.mean()) ** 2))


def loo_demo():
    X, y, _, _ = cvdata()
    n = len(y)
    lam = 20.0
    H = X @ np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T)
    h = np.diag(H)
    short = (y - H @ y) / (1 - h)
    brute = []
    for i in range(n):
        m = np.ones(n, bool)
        m[i] = False
        brute.append(y[i] - X[i] @ ridge(X[m], y[m], lam))
    return np.array(brute), short


def lc_data():
    ns = [12, 16, 24, 40, 70, 120, 200]
    out = {}
    for deg in (1, 9):
        T, V = [], []
        for n in ns:
            tt, vv = [], []
            for r in range(25):
                R = np.random.RandomState(1000 * deg + 10 * n + r)
                x = R.uniform(0, 1, n)
                y = np.sin(2 * np.pi * x) + R.normal(0, .3, n)
                xv = R.uniform(0, 1, 300)
                yv = np.sin(2 * np.pi * xv) + R.normal(0, .3, 300)
                _, a, b = fit_err(x, y, xv, yv, deg)
                tt.append(a)
                vv.append(b)
            T.append(float(np.median(tt)))
            V.append(float(np.median(vv)))
        out[deg] = (ns, T, V)
    return out


_SIM = None


def ksim():
    global _SIM
    if _SIM is None:
        R = np.random.RandomState(0)
        n, d, sg = 40, 15, 1.0
        th = R.normal(0, 0.6, d)
        ks = (2, 5, 10, 40)
        tr, res = [], {k: [] for k in ks}
        for rep in range(250):
            X = R.normal(size=(n, d))
            y = X @ th + sg * R.normal(size=n)
            b = ridge(X, y, 1.0)
            Xt = R.normal(size=(4000, d))
            yt = Xt @ th + sg * R.normal(size=4000)
            tr.append(np.mean((yt - Xt @ b) ** 2))
            for k in ks:
                f = np.array_split(np.random.RandomState(rep).permutation(n), k)
                s = 0
                for j in range(k):
                    va = f[j]
                    t = np.concatenate([f[i] for i in range(k) if i != j])
                    s += np.sum((y[va] - X[va] @ ridge(X[t], y[t], 1.0)) ** 2)
                res[k].append(s / n)
        _SIM = (np.array(tr), {k: np.array(v) for k, v in res.items()})
    return _SIM
