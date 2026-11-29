import sys, os, math
path = "/home/user/fusion-recreation/phone-dock/booklet/make_booklet.py"
src = open(path).read(); src = src[:src.index("# ---------- pages ----------")]
OUT = sys.argv[1]; sys.argv = [path, OUT]
ns = {"__file__": path, "__name__": "x"}; exec(compile(src, path, "exec"), ns)
G, P, mv, inner = ns["G"], ns["P0"], ns["make_view"], ns["inner"]
add, mul, place, circle, rrect, hull, dot = ns["add"], ns["mul"], ns["place"], ns["circle"], ns["rrect"], G["hull"], G["dot"]
ex, up_t, n_f = ns["ex"], ns["up_t"], ns["n_f"]
WX, PX, FY = ns["WX"], ns["PX"], ns["FY"]
T = math.radians(P["pad_tilt"])
BODY, BODY_SH, TOP = "#E6E2DB", "#B5AFA6", "#F1EEE9"
METAL, METAL_SH = "#A7A39C", "#66635E"

# ---------- organic pebble geometry ----------
L, Wd, Hb = 232.0, 112.0, 24.0          # pebble base length, width, crown height
def pebble_outline(scale, n=96, ex_=2.6):
    a, b = L/2 * scale, Wd/2 * scale
    pts = []
    for i in range(n):
        t = 2*math.pi*i/n
        c, s = math.cos(t), math.sin(t)
        x = a * math.copysign(abs(c)**(2/ex_), c)
        y = b * math.copysign(abs(s)**(2/ex_), s)
        y *= 1 - 0.06 * (x / a)        # slightly egg-shaped: fuller on the watch side
        pts.append((x, y))
    return pts
# base profile: (z, scale) bottom chamfer -> bulge -> soft crown
BASE_PROF = [(0, 0.955), (1.5, 0.985), (4, 1.0), (10, 1.0), (15, 0.99), (19, 0.965), (21.5, 0.93), (23, 0.88), (24, 0.80)]
BASE_TOP = 24.0

def ring(v, rings, fill, stroke=True):
    for i in range(len(rings) - 1):
        pts = hull([v.p(q) for q in rings[i] + rings[i+1]])
        v.poly(pts, fill, fill if stroke else "none", 0.8, raw=True)

def base(v):
    rings = [place(pebble_outline(s), (0, 0, z), (1, 0, 0), (0, 1, 0)) for z, s in BASE_PROF]
    g = v.grad(rings[2] + rings[-1], [(0, BODY_SH), (0.55, BODY), (1, BODY_SH)])
    ring(v, rings[:2], "#9C968D")
    ring(v, rings[1:6], g)
    ring(v, rings[5:], TOP)
    v.poly(rings[-1], TOP)
    # crown highlight
    v.poly(place(pebble_outline(0.62), (0, 0, BASE_TOP + 0.05), (1, 0, 0), (0, 1, 0)), "#F5F3EF")

def zsurf(x, y):
    return BASE_TOP - 0.4

# ---------- melting tower (post / cradle) ----------
def tower(v, cx, cy, shape, z_top, w0, d0, w_top, d_top, flare, top_r, col=BODY, col_sh=BODY_SH):
    """shape(w,d) -> 2D outline. Horizontal slices with a flare into the base and a domed top."""
    zb = BASE_TOP - 1.5
    zs = []
    for k in range(8):                      # flare (concave blend)
        a = math.radians(90 * k / 7)
        zs.append((zb + flare * (1 - math.cos(a)), flare * (1 - math.sin(a))))
    for k in range(1, 5):
        zs.append((zb + flare + (z_top - top_r - zb - flare) * k / 4, 0.0))
    for k in range(1, 8):                   # dome
        a = math.radians(90 * k / 7)
        zs.append((z_top - top_r + top_r * math.sin(a), -top_r * (1 - math.cos(a))))
    rings = []
    for z, off in zs:
        f = (z - zb) / max(z_top - zb, 1e-6)
        w = w0 + (w_top - w0) * f; d = d0 + (d_top - d0) * f
        rings.append(place(shape(max(w + 2*off, 1), max(d + 2*off, 1)), (cx, cy, z), (1, 0, 0), (0, 1, 0)))
    g = v.grad(rings[7] + rings[-6], [(0, col_sh), (0.45, col), (1, col_sh)])
    gf = v.grad(rings[0] + rings[7], [(0, col), (0.5, col), (1, TOP)], vertical=True)
    ring(v, rings[:8], gf)
    ring(v, rings[7:], g)
    ring(v, rings[-5:], TOP)
    v.poly(rings[-1], TOP)
    return rings

def ellipse(w, d, n=48):
    return [(w/2*math.cos(2*math.pi*i/n), d/2*math.sin(2*math.pi*i/n)) for i in range(n)]
def squircle(w, d, n=64, e=3.2):
    pts = []
    for i in range(n):
        t = 2*math.pi*i/n; c, s = math.cos(t), math.sin(t)
        pts.append((w/2*math.copysign(abs(c)**(2/e), c), d/2*math.copysign(abs(s)**(2/e), s)))
    return pts

def post(v):
    tower(v, WX, FY, ellipse, P["post_h"], P["post_d"] + 4, P["post_d"] + 2, P["post_d"] - 3, P["post_d"] - 5, 9, 10)
    fy = FY - (P["post_d"] - 1) / 2 + 1
    if dot(v.d, (0, 1, 0)) <= 0: return
    v.poly(place(circle(P["watch_pocket_d"]/2), (WX, fy - 1, P["watch_z"]), (1, 0, 0), (0, 0, 1)), "#38383C")
    v.poly(place(circle(P["watch_pocket_d"]/2 - 4), (WX, fy - 1.1, P["watch_z"]), (1, 0, 0), (0, 0, 1)), "#E7E5E1")

def cradle(v):
    r = tower(v, PX, FY, squircle, P["pods_top_z"], P["cradle_l"] + 6, P["cradle_t"] + 6, P["cradle_l"] - 2, P["cradle_t"] - 2, 8, 7)
    if dot(v.d, (0, 0, 1)) < -0.05:
        v.poly(place(squircle(P["well_l"], P["well_t"]), (PX, FY, P["pods_top_z"] + 0.05), (1, 0, 0), (0, 1, 0)), "#18181B")

# ---------- swooping stem: horizontal slices along a curved spine ----------
B = (0, P["pad_y"], P["pad_z"])
def spine(t):
    p0 = (0, 4.0, BASE_TOP - 1); p1 = (0, -6.0, 72.0); p2 = add(B, mul(n_f, -P["stem_t"] * 0.55))
    return tuple((1-t)**2*p0[i] + 2*(1-t)*t*p1[i] + t*t*p2[i] for i in range(3))
def stem(v):
    rings = []
    N = 26
    for k in range(N + 1):
        t = k / N
        c = spine(t)
        w = 50 - 28 * t**0.8          # width taper 50 -> 22
        d = 34 - 21 * t**0.7          # thickness taper 34 -> 13
        if t < 0.12:                   # flare into the pebble
            s = (0.12 - t) / 0.12
            w += 24 * s**2; d += 16 * s**2
        rings.append(place(ellipse(w, d), c, (1, 0, 0), (0, 1, 0)))
    g = v.grad(rings[6] + rings[-1], [(0, METAL_SH), (0.5, METAL), (1, METAL_SH)])
    gf = v.grad(rings[0] + rings[5], [(0, METAL), (0.6, METAL), (1, TOP)], vertical=True)
    ring(v, rings[:6], gf)
    ring(v, rings[5:], g)


def hub_pad(v, show_face=True):
    # soft hub cup (lofted from stem into the pad back)
    rings = []
    for k in range(7):
        a = math.radians(90 * k / 6)
        r = 14 + (P["pad_d"]/2 - 2 - 14) * math.sin(a)
        rings.append(place(circle(r), add(B, mul(n_f, -9 + 9 * math.sin(a) ** 0.6)), ex, up_t))
    g = v.grad(rings[0] + rings[-1], [(0, METAL_SH), (0.5, METAL), (1, METAL_SH)])
    ring(v, rings, g)
    G["draw_pad"](v)
    if dot(v.d, n_f) < 0 and show_face:
        v.poly(place(circle(P["puck_pocket_d"]/2), add(G["padF"], mul(n_f, 0.06)), ex, up_t), "#3A3A3E")

def scene(v, cam_back=False):
    G["BODY"], G["BODY_SH"], G["BODY_DK"], G["BODY_TOP"] = BODY, BODY_SH, "#8E8A84", TOP
    G["STEM"], G["STEM_SH"] = METAL, METAL_SH
    G["draw_shadow"](v, 0, 0)
    base(v)
    if cam_back:
        post(v); cradle(v); stem(v); hub_pad(v)
    else:
        stem(v); hub_pad(v); post(v); cradle(v)

def phone(v):
    G["draw_phone"](v, True)

W, H = 1800, 1150
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#17181B"/>',
     '<text x="50" y="74" font-size="42" font-weight="700" fill="#F4F1EC" font-family="Arial">Organic direction: "river pebble"</text>',
     '<text x="52" y="112" font-size="21" fill="#A8A39B" font-family="Arial">Domed pebble base, a swooping tapered neck that grows out of it, towers that melt into the surface. Same parts, same parameters at the core.</text>']
v1 = mv("hero", 3.6, (0, 0, 70), W=1100, H=900); scene(v1); phone(v1)
o.append(f'<svg x="20" y="130" width="1100" height="900" viewBox="0 0 {v1.W} {v1.H}">{inner(v1.svg(v1.W, v1.H)).replace("{{clock}}", "#FF8A3D")}</svg>')
v2 = mv("front", 2.1, (0, 0, 80), W=640, H=470); scene(v2); phone(v2)
o.append(f'<rect x="1140" y="150" width="620" height="440" rx="14" fill="#1F2024"/><text x="1160" y="182" font-size="17" font-weight="700" letter-spacing="2" fill="#A8A39B" font-family="Arial">FRONT: LANDSCAPE STANDBY</text>')
o.append(f'<svg x="1140" y="190" width="620" height="400" viewBox="0 0 {v2.W} {v2.H}">{inner(v2.svg(v2.W, v2.H)).replace("{{clock}}", "#FF8A3D")}</svg>')
v3 = mv("rear34", 2.4, (0, 10, 70), W=640, H=470); scene(v3, cam_back=True)
o.append(f'<rect x="1140" y="610" width="620" height="440" rx="14" fill="#1F2024"/><text x="1160" y="642" font-size="17" font-weight="700" letter-spacing="2" fill="#A8A39B" font-family="Arial">REAR: NECK FLOWS INTO A CUPPED PAD</text>')
o.append(f'<svg x="1140" y="650" width="620" height="400" viewBox="0 0 {v3.W} {v3.H}">{inner(v3.svg(v3.W, v3.H))}</svg>')
o.append('<text x="52" y="1100" font-size="19" fill="#A8A39B" font-family="Arial">Draft only. In Fusion: Loft with rails (neck, base), variable-radius fillets (blends), still fully parametric.</text>')
o.append("</svg>")
s = "".join(o)
open(os.path.join(OUT, "organic.svg"), "w").write(s)
print("ok")
