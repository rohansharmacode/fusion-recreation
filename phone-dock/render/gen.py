"""Generate the concept-render artboards (.dc.html) from params_model.py.

Orthographic projection of simple solids (prisms, cylinders, discs) built
from the real parameter values. Run: python3 gen.py <out_root>
"""
import math, os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from params_model import evaluate

P = evaluate()
T = math.radians(P["pad_tilt"])
OUT = sys.argv[1]

# ---------- vector helpers ----------
def add(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def mul(a, k): return (a[0]*k, a[1]*k, a[2]*k)
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]

def rrect(w, h, r, n=8):
    """Rounded rectangle outline centred at 0 in local (s,t)."""
    r = min(r, w/2, h/2)
    pts = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n)
            pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    return pts

def circle(r, n=48):
    return [(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n)) for i in range(n)]

def pill(l, w, inset=0.0, n=24):
    r = w/2 - inset
    hx = l/2 - w/2
    pts = []
    for i in range(n+1):
        a = math.radians(-90 + 180*i/n); pts.append((hx + r*math.cos(a), r*math.sin(a)))
    for i in range(n+1):
        a = math.radians(90 + 180*i/n); pts.append((-hx + r*math.cos(a), r*math.sin(a)))
    return pts

def place(pts2, origin, e1, e2):
    return [add(origin, add(mul(e1, s), mul(e2, t))) for s, t in pts2]

def hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3: return pts
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

# ---------- cameras ----------
def camera(az_deg, el_deg):
    a, e = math.radians(az_deg), math.radians(el_deg)
    d = (-math.sin(a)*math.cos(e), math.cos(a)*math.cos(e), -math.sin(e))
    r = (math.cos(a), math.sin(a), 0.0)
    u = (-math.sin(a)*math.sin(e), math.cos(a)*math.sin(e), math.cos(e))
    return r, u, d

CAMS = {
    "front": ((1, 0, 0), (0, 0, 1), (0, 1, 0)),
    "back": ((-1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "side": ((0, 1, 0), (0, 0, 1), (-1, 0, 0)),
    "top": ((1, 0, 0), (0, 1, 0), (0, 0, -1)),
    "hero": camera(32, 20),
    "rear34": camera(148, 18),
}

class View:
    def __init__(self, cam, scale, cx, cy):
        self.r, self.u, self.d = CAMS[cam]
        self.k, self.cx, self.cy = scale, cx, cy
        self.out = []
        self.defs = []
        self.gid = 0
    def p(self, P3):
        return (self.cx + self.k*dot(P3, self.r), self.cy - self.k*dot(P3, self.u))
    def vec(self, v):
        return (self.k*dot(v, self.r), -self.k*dot(v, self.u))
    def poly(self, pts3, fill, stroke="none", sw=0, op=1.0, raw=False):
        pts = [self.p(q) for q in pts3] if not raw else pts3
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
        o = f' opacity="{op}"' if op < 1 else ""
        self.out.append(f'<path d="{d}" fill="{fill}"{st}{o}/>')
    def solid(self, a3, b3, side, top=None, stroke="none", sw=0):
        """Prism between outlines a3 and b3: hull as side, b3 as cap."""
        h = hull([self.p(q) for q in a3 + b3])
        self.poly(h, side, stroke, sw, raw=True)
        if top:
            self.poly(b3, top)
    def grad(self, pts3, stops, vertical=False):
        """Screen-space linear gradient across the projected extent."""
        pts = [self.p(q) for q in pts3]
        xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
        self.gid += 1
        gid = f"g{self.gid}"
        x1, y1, x2, y2 = (min(xs), 0, max(xs), 0) if not vertical else (0, min(ys), 0, max(ys))
        s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        self.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}">{s}</linearGradient>')
        return f"url(#{gid})"
    def text(self, x, y, s, size=13, fill="#9A968F", anchor="start", weight=500, family="JetBrains Mono, monospace"):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" font-family="{family}">{s}</text>')
    def line(self, a, b, stroke="#6E6A64", sw=1, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
    def dim_v(self, x, ya, yb, label, side=1):
        """Vertical dimension line at screen x between screen ya, yb."""
        c = "#8C8880"
        self.line((x, ya), (x, yb), c, 1)
        for y in (ya, yb):
            self.line((x-5, y), (x+5, y), c, 1)
        self.text(x + 10*side, (ya+yb)/2 + 4, label, 12, "#B9B4AC", "start" if side > 0 else "end")
    def dim_h(self, y, xa, xb, label):
        c = "#8C8880"
        self.line((xa, y), (xb, y), c, 1)
        for x in (xa, xb):
            self.line((x, y-5), (x, y+5), c, 1)
        self.text((xa+xb)/2, y - 9, label, 12, "#B9B4AC", "middle")
    def svg(self, w, h):
        return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="concept render" xmlns="http://www.w3.org/2000/svg">'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.out)}</svg>')

# ---------- palette (tokens replaced by tweak holes) ----------
BODY, BODY_SH, BODY_DK, BODY_TOP = "{{body}}", "{{bodySh}}", "{{bodyDk}}", "{{bodyTop}}"
STEM, STEM_SH = "{{metal}}", "{{metalSh}}"
GLASS, TI, TI_SH = "#0B0B0D", "#8E8A84", "#5E5B57"
WELL = "#141417"
PODS, PODS_SH = "#F4F3F1", "#D6D4D0"

# ---------- geometry ----------
bt, bl, bw = P["base_t"], P["base_l"], P["base_w"]
up_t = (0, math.sin(T), math.cos(T))         # up the tilted pad plane
n_f = (0, -math.cos(T), math.sin(T))         # pad face normal (forward)
ex = (1, 0, 0)
B = (0, P["pad_y"], P["pad_z"])             # pad back-face centre
padF = add(B, mul(n_f, P["pad_t"]))         # pad front = puck face
phF = add(padF, mul(n_f, P["phone_t"]))     # phone screen plane centre
foot = (0, P["stem_y"], bt)
WX, PX, FY = P["watch_x"], P["pods_x"], P["front_y"]
flat_y = FY - P["post_d"]/2 + 1.5            # post front flat (puck face)


# ---------- rounded solids: stacked rings, hulled pairwise ----------
def ring_profile(z0, z1, top_r=0.0, flare_r=0.0, n=5):
    """List of (z, offset) from bottom to top. offset > 0 grows the outline
    (concave blend into the surface below), offset < 0 shrinks it (convex round)."""
    out = []
    if flare_r > 0:
        for k in range(n + 1):
            t = math.radians(90 * k / n)
            out.append((z0 + flare_r * (1 - math.cos(t)), flare_r * (1 - math.sin(t))))
    else:
        out.append((z0, 0.0))
    if top_r > 0:
        for k in range(n + 1):
            t = math.radians(90 * k / n)
            out.append((z1 - top_r + top_r * math.sin(t), -top_r * (1 - math.cos(t))))
    else:
        out.append((z1, 0.0))
    return out

def ringstack(v, rings, side, top=None, top_from=None):
    """rings: list of 3D outlines bottom to top. Hull each consecutive pair.
    Rings from index top_from on are painted with top (the rounded shoulder)."""
    for i in range(len(rings) - 1):
        fill = top if (top and top_from is not None and i >= top_from) else side
        v.poly(hull([v.p(q) for q in rings[i] + rings[i + 1]]), fill, fill, 0.9, raw=True)

def vertical_solid(v, outline_at, cx, cy, z0, z1, top_r, flare_r, light, cap=True):
    prof = ring_profile(z0, z1, top_r, flare_r)
    rings = [place(outline_at(o), (cx, cy, z), (1, 0, 0), (0, 1, 0)) for z, o in prof]
    g = v.grad(rings[0] + rings[-1], light)
    up = dot(v.d, (0, 0, 1)) < -0.05
    n_flare = 6 if flare_r > 0 else 1
    ringstack(v, rings, g, BODY_TOP if up else None, len(rings) - 4 if up else None)
    if cap and up:
        v.poly(rings[-1], BODY_TOP)
    return rings

def draw_base(v):
    ch = P["base_chamfer"]
    z0 = place(pill(bl, bw, ch), (0, 0, 0), (1, 0, 0), (0, 1, 0))
    z1 = place(pill(bl, bw), (0, 0, ch), (1, 0, 0), (0, 1, 0))
    v.solid(z0, z1, BODY_DK)
    vertical_solid(v, lambda o: pill(bl, bw, -o), 0, 0, ch, bt, P["soft_r"], 0,
                   [(0, BODY_SH), (0.55, BODY), (1, BODY_SH)])

def draw_shadow(v, w, h):
    # soft contact shadow under the base
    pts = [v.p(q) for q in place(pill(bl, bw), (0, 0, 0), (1, 0, 0), (0, 1, 0))]
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    cx, cy = (min(xs)+max(xs))/2, max(ys)
    rx = (max(xs)-min(xs))/2 * 1.04
    ry = max(10, (max(ys)-min(ys))/2 * 0.9) if dot(v.d, (0, 0, 1)) < -0.2 else 14
    v.defs.append('<radialGradient id="sh"><stop offset="0" stop-color="#000" stop-opacity="0.55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
    if dot(v.d, (0, 0, 1)) < -0.2:
        cy = (min(ys)+max(ys))/2 + 10
    v.out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#sh)"/>')

def stem_rings():
    """Horizontal slices (so the flare sits flat on the base), last ring square to the stem at the pad centre."""
    H, fb = P["pad_z"] - bt, P["foot_blend_r"]
    tc = P["stem_t"] / math.cos(T)          # horizontal thickness of the leaning stem
    rings = []
    hs = [fb * (1 - math.cos(math.radians(90 * k / 6))) for k in range(7)] + [H * f for f in (0.35, 0.7)]
    for h in hs:
        w = P["stem_w_foot"] + (P["stem_w"] - P["stem_w_foot"]) * h / H
        e = fb - math.sqrt(max(0.0, fb*fb - (fb - h)**2)) if h < fb else 0.0
        c = (0, P["stem_y"] + h * math.tan(T) + tc / 2, bt + h)
        rings.append(place(rrect(w + 2*e, tc + 2*e, P["stem_r"] + e), c, (1, 0, 0), (0, 1, 0)))
    rings.append(place(rrect(P["stem_w"], P["stem_t"], P["stem_r"]), add(B, mul(n_f, -P["stem_t"]/2)), ex, n_f))
    return rings

def draw_stem(v):
    rings = stem_rings()
    # the blend reads as the base rising into the stem: body colour at the foot, metal at the top
    gf = v.grad(rings[0] + rings[6], [(0, STEM), (0.55, STEM), (1, BODY_TOP)], vertical=True)
    g = v.grad(rings[-1] + rings[6], [(0, STEM_SH), (0.5, STEM), (1, STEM_SH)])
    ringstack(v, rings[:7], gf)
    ringstack(v, rings[6:], g)

def draw_hub(v):
    """Round hub behind the pad; the stem grows out of it."""
    r, t, sr = P["hub_d"]/2, P["hub_t"], P["soft_r"]
    rings = []
    for k in range(6):
        a = math.radians(90 * k / 5)
        rings.append(place(circle(r - sr * (1 - math.sin(a))), add(B, mul(n_f, -t + sr * (1 - math.cos(a)))), ex, up_t))
    rings.append(place(circle(r), B, ex, up_t))
    g = v.grad(rings[0] + rings[-1], [(0, STEM_SH), (0.5, STEM), (1, STEM_SH)])
    ringstack(v, rings, g)
    if dot(v.d, n_f) > 0:
        v.poly(rings[0], STEM)

def draw_pad(v):
    r, t, fr = P["pad_d"]/2, P["pad_t"], P["fillet_r"]
    rings = []
    for k in range(5):
        a = math.radians(90 * k / 4)
        rings.append(place(circle(r - fr * (1 - math.sin(a))), add(B, mul(n_f, fr * (1 - math.cos(a)))), ex, up_t))
    for k in range(5):
        a = math.radians(90 * k / 4)
        rings.append(place(circle(r - fr * (1 - math.cos(a))), add(B, mul(n_f, t - fr + fr * math.sin(a))), ex, up_t))
    g = v.grad(rings[0] + rings[-1], [(0, STEM_SH), (0.5, STEM), (1, STEM_SH)])
    ringstack(v, rings, g)
    front = rings[-1]
    if dot(v.d, n_f) < 0:
        v.poly(front, "#1E1F22")
        v.poly(place(circle(P["puck_d"]/2), padF, ex, up_t), "#E9E8E5")
        v.poly(place(circle(P["puck_d"]/2 - 9), padF, ex, up_t), "#D8D6D2")

def draw_phone(v, landscape=True, clock=True):
    pw, ph = (P["phone_h"], P["phone_w"]) if landscape else (P["phone_w"], P["phone_h"])
    o = rrect(pw, ph, P["phone_corner_r"])
    back = place(o, padF, ex, up_t)
    front = place(o, phF, ex, up_t)
    v.solid(back, front, TI, stroke=TI_SH, sw=1)
    facing = dot(v.d, n_f) < 0
    if facing:
        v.poly(front, GLASS, "#3A3936", 1.2)
        inner = rrect(pw - 2*P["bezel"], ph - 2*P["bezel"], P["phone_corner_r"] - P["bezel"])
        v.poly(place(inner, phF, ex, up_t), "#050506")
        if clock:
            # map local mm (s right, t down) onto the screen plane
            e1 = v.vec(ex); e2 = v.vec(mul(up_t, -1)); o2 = v.p(phF)
            if landscape:
                txt = ('<text x="0" y="10" font-size="30" text-anchor="middle" fill="{{clock}}" '
                       'font-family="Space Grotesk, sans-serif" font-weight="300" letter-spacing="-1">10:09</text>'
                       '<text x="0" y="-19" font-size="4.5" text-anchor="middle" fill="#6F6B66" '
                       'font-family="Inter, sans-serif" letter-spacing="1.5">SAT 28 NOV</text>')
            else:
                txt = ('<text x="0" y="-12" font-size="26" text-anchor="middle" fill="{{clock}}" '
                       'font-family="Space Grotesk, sans-serif" font-weight="300">10:09</text>'
                       '<text x="0" y="-38" font-size="4.5" text-anchor="middle" fill="#6F6B66" '
                       'font-family="Inter, sans-serif" letter-spacing="1.2">SAT 28 NOV</text>')
            v.out.append(f'<g transform="translate({o2[0]:.1f} {o2[1]:.1f}) matrix({e1[0]:.4f} {e1[1]:.4f} {e2[0]:.4f} {e2[1]:.4f} 0 0)">{txt}</g>')
    else:
        v.poly(back, "#6F6C67", TI_SH, 1)
        # camera plateau: top-left of the back when the phone is landscape (camera end to the right from the front)
        if landscape:
            cs = pw/2 - P["cam_inset"] - P["cam_h"]/2
            ct = ph/2 - P["cam_inset"] - P["cam_w"]/2
            plat = place(rrect(P["cam_h"], P["cam_w"], 8), add(padF, add(mul(ex, cs), mul(up_t, ct))), ex, up_t)
            v.poly(plat, "#5A5753", "#3E3C39", 1)
            for ds, dt in ((-9, 9), (9, 9), (-9, -9)):
                c = add(padF, add(mul(ex, cs+ds), mul(up_t, ct+dt)))
                v.poly(place(circle(P["lens_d"]/2, 32), add(c, mul(n_f, -0.5)), ex, up_t), "#26262A", "#77736D", 1)
            c = add(padF, add(mul(ex, cs+9), mul(up_t, ct-9)))
            v.poly(place(circle(P["flash_d"]/2, 24), c, ex, up_t), "#C9C3B6")

def draw_post(v):
    r = P["post_d"]/2
    vertical_solid(v, lambda o: circle(r + o), WX, FY, bt, P["post_h"], 3 * P["fillet_r"], P["soft_r"],
                   [(0, BODY_SH), (0.45, BODY), (1, BODY_SH)])
    # chin rest
    cw = 22
    cz = P["chin_z"]
    chin_b = [(WX - cw/2, flat_y, cz - P["chin_t"]), (WX + cw/2, flat_y, cz - P["chin_t"]),
              (WX + cw/2, flat_y - P["chin_d"], cz - P["chin_t"]), (WX - cw/2, flat_y - P["chin_d"], cz - P["chin_t"])]
    chin_t = [(x, y, cz) for x, y, _ in chin_b]
    if dot(v.d, (0, 1, 0)) < -0.5:
        return
    v.solid(chin_b, chin_t, BODY_SH, BODY_TOP if dot(v.d, (0, 0, 1)) < -0.05 else None)

def draw_watch(v):
    c = (WX, flat_y, P["watch_z"])
    w, h, d = 46, P["watch_case_w"], 9.7
    o = rrect(w, h, 10)
    back = place(o, c, (1, 0, 0), (0, 0, 1))
    front = place(o, add(c, (0, -d, 0)), (1, 0, 0), (0, 0, 1))
    v.solid(back, front, "#2A2A2D", stroke="#4A4946", sw=1)
    if dot(v.d, (0, -1, 0)) < 0:
        v.poly(front, "#121214", "#3A3936", 1)
        v.poly(place(rrect(w - 6, h - 6, 7), add(c, (0, -d - 0.1, 0)), (1, 0, 0), (0, 0, 1)), "#050506")
        p0 = v.p(add(c, (0, -d - 0.2, 0)))
        e1 = v.vec((1, 0, 0)); e2 = v.vec((0, 0, -1))
        v.out.append(f'<g transform="translate({p0[0]:.1f} {p0[1]:.1f}) matrix({e1[0]:.4f} {e1[1]:.4f} {e2[0]:.4f} {e2[1]:.4f} 0 0)">'
                     '<text x="0" y="5" font-size="15" text-anchor="middle" fill="{{clock}}" font-family="Space Grotesk, sans-serif" font-weight="300">10:09</text></g>')

def draw_band(v):
    # watch band loop wrapped round the post, behind the case
    r = P["post_d"]/2 + 1.6
    lo = place(circle(r), (WX, FY, P["watch_z"] - 11), (1, 0, 0), (0, 1, 0))
    hi = place(circle(r), (WX, FY, P["watch_z"] + 11), (1, 0, 0), (0, 1, 0))
    v.solid(lo, hi, "#3B3C40")

def draw_cradle(v, pods=True):
    cr = 2 * P["wall"]
    vertical_solid(v, lambda o: rrect(P["cradle_l"] + 2*o, P["cradle_t"] + 2*o, cr + o), PX, FY, bt, P["pods_top_z"],
                   P["soft_r"], P["soft_r"], [(0, BODY_SH), (0.5, BODY), (1, BODY_SH)])
    if dot(v.d, (0, 0, 1)) < -0.05:
        v.poly(place(rrect(P["well_l"], P["well_t"], cr), (PX, FY, P["pods_top_z"]), (1, 0, 0), (0, 1, 0)), WELL)
    if pods:
        po = rrect(P["pods_w"], P["pods_t"], 9)
        zb = P["pods_top_z"] if dot(v.d, (0, 0, 1)) < -0.05 or abs(dot(v.d, (0, 0, 1))) < 0.05 else P["pods_floor_z"]
        pb = place(po, (PX, FY, P["pods_top_z"]), (1, 0, 0), (0, 1, 0))
        pt_ = place(rrect(P["pods_w"] - 3, P["pods_t"] - 3, 8), (PX, FY, P["pods_floor_z"] + P["pods_h"]), (1, 0, 0), (0, 1, 0))
        g2 = v.grad(pb + pt_, [(0, PODS_SH), (0.5, PODS), (1, PODS_SH)])
        v.solid(pb, pt_, g2, "#FBFAF8" if dot(v.d, (0, 0, 1)) < -0.05 else None)
        # lid seam
        zs = P["pods_floor_z"] + P["pods_h"] - 13
        seam = place(rrect(P["pods_w"] + 0.2, P["pods_t"] + 0.2, 9), (PX, FY, zs), (1, 0, 0), (0, 1, 0))
        if abs(abs(dot(v.d, (0, 1, 0))) - 1) < 1e-6:
            pa, pb = v.p((PX - P["pods_w"]/2, FY, zs)), v.p((PX + P["pods_w"]/2, FY, zs))
            v.line(pa, pb, "#BDBAB5", 1)

# ---------- views ----------
def view_front(portrait=False):
    W, H, k = 1200, 760, (3.0 if portrait else 3.6)
    v = View("front", k, W/2, H - 110)
    draw_shadow(v, W, H)
    draw_stem(v)
    draw_hub(v)
    draw_pad(v)
    draw_phone(v, landscape=not portrait)
    draw_base(v)
    draw_post(v)
    draw_watch(v)
    draw_cradle(v)
    # dimensions
    y_tab = v.p((0, 0, 0))[1]
    xl = v.p((-bl/2, 0, 0))[0] - 40
    v.dim_v(xl, y_tab, v.p((0, 0, P["pad_z"]))[1], f'pad_z {P["pad_z"]:.1f}', -1)
    if portrait:
        yb = v.p((0, 0, P["pad_z"] - P["phone_h"]/2*math.cos(T)))[1]
        v.dim_v(v.p((-P["phone_w"]/2 + 7, 0, 0))[0], v.p((0, 0, bt))[1], yb, f'float {P["portrait_gap"]:.1f}')
    else:
        yb = v.p((0, 0, P["pad_z"] - P["phone_w"]/2*math.cos(T)))[1]
        v.dim_v(v.p((WX, 0, 0))[0] - 26, v.p((0, 0, P["post_h"]))[1], yb, f'{P["land_gap"]:.1f}', -1)
        v.dim_v(v.p((PX + P["pods_w"]/2, 0, 0))[0] + 50, v.p((0, 0, P["pods_floor_z"] + P["pods_h"]))[1], yb, f'{P["land_gap_pods"]:.1f}')
    v.dim_h(y_tab + 40, v.p((-bl/2, 0, 0))[0], v.p((bl/2, 0, 0))[0], f'base_l {bl:.0f}')
    return v.svg(W, H)

def view_hero():
    W, H, k = 1360, 760, 2.95
    v = View("hero", k, W/2 - 10, H/2 + 150)
    draw_shadow(v, W, H)
    draw_base(v)
    draw_stem(v)
    draw_hub(v)
    draw_pad(v)
    draw_phone(v, landscape=True)
    draw_band(v)
    draw_post(v)
    draw_watch(v)
    draw_cradle(v)
    return v.svg(W, H)

def view_side():
    W, H, k = 1200, 760, 3.6
    v = View("side", k, W/2 - 10, H - 120)
    draw_shadow(v, W, H)
    draw_base(v)
    draw_post(v)
    draw_watch(v)
    draw_stem(v)
    draw_hub(v)
    draw_pad(v)
    draw_phone(v, landscape=True)
    draw_cradle(v)
    # tilt reference
    p0 = v.p(foot); p1 = v.p(add(foot, (0, 0, 70)))
    v.line(p0, p1, "#8C8880", 1, "4 4")
    v.text(p1[0] + 8, p1[1] + 30, f'{P["pad_tilt"]:.0f}°', 13, "#B9B4AC")
    y_tab = v.p((0, 0, 0))[1]
    v.dim_h(y_tab + 40, v.p((0, -bw/2, 0))[0], v.p((0, bw/2, 0))[0], f'base_w {bw:.0f}')
    v.dim_v(v.p((0, bw/2, 0))[0] + 60, y_tab, v.p((0, 0, P["pad_z"]))[1], f'pad_z {P["pad_z"]:.1f}')
    v.dim_v(v.p((0, -bw/2, 0))[0] - 40, y_tab, v.p((0, 0, P["watch_z"]))[1], f'watch_z {P["watch_z"]:.0f}', -1)
    v.dim_v(v.p((0, -bw/2, 0))[0] - 110, y_tab, v.p((0, 0, bt))[1], f'base_t {bt:.0f}', -1)
    return v.svg(W, H)

def view_top():
    W, H, k = 1200, 760, 3.6
    v = View("top", k, W/2, H/2 + 20)
    draw_base(v)
    draw_band(v)
    draw_post(v)
    draw_watch(v)
    draw_cradle(v)
    draw_stem(v)
    draw_hub(v)
    draw_pad(v)
    draw_phone(v, landscape=True, clock=False)
    # hidden: steel plate and cable channels (dashed)
    def dash_poly(pts3, color):
        pts = [v.p(q) for q in pts3]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        v.out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.4" stroke-dasharray="6 5"/>')
    dash_poly(place(rrect(P["plate_l"], P["plate_w"], 2), (0, P["plate_y"], 0), (1, 0, 0), (0, 1, 0)), "#7FA7D9")
    cy = P["chan_y"]
    chan = [(WX, FY, 0), (WX, cy, 0), (PX, cy, 0), (PX, FY, 0)]
    pts = [v.p(q) for q in chan]
    v.out.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="#E39A5B" stroke-width="2" stroke-dasharray="6 5"/>')
    a, b = v.p((0, P["stem_y"], 0)), v.p((0, bw/2, 0))
    v.line(a, b, "#E39A5B", 2, "6 5")
    v.text(v.p((0, P["plate_y"], 0))[0], v.p((0, P["plate_y"], 0))[1] + 5, "steel plate", 12, "#7FA7D9", "middle")
    v.text(v.p((PX - 10, cy, 0))[0], v.p((0, cy, 0))[1] - 8, "cable channels (underside)", 12, "#E39A5B", "end")
    y0 = v.p((0, -bw/2, 0))[1] + 46
    v.dim_h(y0, v.p((WX, 0, 0))[0], v.p((PX, 0, 0))[0], f'2 × pods_x = {2*PX:.0f}')
    return v.svg(W, H)

def view_back():
    W, H, k = 1200, 760, 3.6
    v = View("back", k, W/2, H - 120)
    draw_shadow(v, W, H)
    draw_cradle(v)
    draw_post(v)
    draw_phone(v, landscape=True)
    draw_pad(v)
    draw_hub(v)
    draw_stem(v)
    draw_base(v)
    # rear grooves with cables, and the single exit
    def cable(pts3, w=P["cable_d"]):
        pts = [v.p(q) for q in pts3]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        v.out.append(f'<path d="{d}" fill="none" stroke="#1B1B1E" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        v.out.append(f'<path d="{d}" fill="none" stroke="#4A4A4F" stroke-width="{w*k*0.35:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity="0.6"/>')
    cable([(0, P["stem_y"] + P["stem_t"]/math.cos(T) + 2, bt + 2), add(B, mul(n_f, -P["hub_t"] - 0.5))], P["cable_d"])
    ex_y = bw/2
    eo = place(rrect(P["exit_w"], P["exit_h"], 2.5), (0, ex_y, P["exit_h"]/2 + 0.6), (1, 0, 0), (0, 0, 1))
    v.poly(eo, WELL)
    for i in (-1, 0, 1):
        x = i * (P["cable_d"] + P["clearance"])
        c = v.p((x, ex_y, P["exit_h"]/2 + 0.6))
        v.out.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{P["cable_d"]/2*k:.1f}" fill="#2A2A2E" stroke="#55555B" stroke-width="1"/>')
    pe = v.p((0, ex_y, P["exit_h"]))
    v.text(pe[0], pe[1] - 30, f'one exit  {P["exit_w"]:.1f} × {P["exit_h"]:.1f}', 13, "#E39A5B", "middle")
    v.line((pe[0], pe[1] - 24), (pe[0], pe[1] - 6), "#E39A5B", 1)
    return v.svg(W, H)

def view_rear34():
    W, H, k = 1100, 760, 3.2
    v = View("rear34", k, W/2, H/2 + 170)
    draw_shadow(v, W, H)
    draw_base(v)
    draw_watch(v)
    draw_post(v)
    draw_cradle(v)
    draw_phone(v, landscape=True)
    draw_pad(v)
    draw_hub(v)
    draw_stem(v)
    pe = v.p((0, bw/2, P["exit_h"]/2 + 0.6))
    v.out.append(f'<ellipse cx="{pe[0]:.1f}" cy="{pe[1]:.1f}" rx="{P["exit_w"]/2*k*0.75:.1f}" ry="{P["exit_h"]/2*k:.1f}" fill="#141417"/>')
    return v.svg(W, H)

# ---------- artboard wrapper ----------
HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Space+Grotesk:wght@300;500&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#C9C4BC}}a:hover{{color:#FFFFFF}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; background: {{{{bg}}}}; font-family: Inter, sans-serif; color: #EDEAE5; display: flex; flex-direction: column; padding: 40px 48px 32px 48px; gap: 8px; overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: baseline">
<div style="display: flex; flex-direction: column; gap: 6px">
<p style="margin: 0; font-size: 12px; letter-spacing: 2.4px; text-transform: uppercase; color: #A8A39B">{kicker}</p>
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 500; font-size: 34px; letter-spacing: -0.5px; color: #F4F1EC">{heading}</h1>
</div>
<p style="margin: 0; font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #A8A39B; text-align: right; white-space: pre-line">{meta}</p>
</div>
<div style="flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0">
{svg}
</div>
<p style="margin: 0; font-size: 14px; line-height: 1.5; color: #BEB9B1; max-width: 900px">{caption}</p>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"finish":{{"editor":"enum","options":["Chalk","Graphite","Sage"],"default":"Chalk","section":"Look"}},"clock":{{"editor":"color","options":["#FF8A3D","#F4F1EC","#7FB2FF"],"default":"#FF8A3D","section":"Look"}},"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
const f = this.props.finish ?? 'Chalk';
const looks = {{
Chalk: {{ body: '#E3DFD8', bodySh: '#B9B3AA', bodyDk: '#8F8A82', bodyTop: '#EEEBE6', metal: '#9A968F', metalSh: '#5F5C57', bg: '#17181B' }},
Graphite: {{ body: '#4A4C51', bodySh: '#2C2D31', bodyDk: '#1F2023', bodyTop: '#5A5C62', metal: '#B8B5AF', metalSh: '#6E6B66', bg: '#E9E7E3' }},
Sage: {{ body: '#A7B3A2', bodySh: '#76826F', bodyDk: '#5B6556', bodyTop: '#B7C2B2', metal: '#D8D4CC', metalSh: '#8C8880', bg: '#16181A' }}
}};
const L = looks[f] || looks.Chalk;
return {{ ...L, clock: this.props.clock ?? '#FF8A3D' }};
}}
}}
</script>
</body>
</html>
"""

def write(name, title, kicker, heading, meta, svg, caption, w, h):
    html = HEAD.format(title=title, kicker=kicker, heading=heading, meta=meta, svg=svg, caption=caption, w=w, h=h)
    os.makedirs(os.path.join(OUT, "project"), exist_ok=True)
    with open(os.path.join(OUT, "project", name), "w") as f:
        f.write(html)

f1 = lambda k: f"{P[k]:.1f}"
write("Main.dc.html", "Dock hero view", "Concept 01 / three-quarter view", "Floating-pad 3-in-1 dock",
      f"base {bl:.0f} × {bw:.0f} × {bt:.0f} mm\npad lean {P['pad_tilt']:.0f}°  ·  pad centre {f1('pad_z')} mm",
      view_hero(),
      "iPhone 16 Pro floats on a MagSafe pad held by a tapered stem that grows out of a round hub and flows into the base. Watch rests on a chin-rest post at the left, AirPods Pro 2 stand in a raised cradle at the right. A steel plate in the pill-shaped base keeps it planted.",
      1440, 900)
write("Rear-Structure.dc.html", "Rear three-quarter, stem structure", "Concept 07 / rear three-quarter", "Stem and hub",
      f"stem {P['stem_w_foot']:.0f} to {P['stem_w']:.0f} wide  ·  hub {f1('hub_d')}\nblend R{P['foot_blend_r']:.0f} at base  ·  soft edges R{P['soft_r']:.0f}",
      view_rear34(),
      "The stem tapers from stem_w_foot at the base to stem_w at the pad, with rounded long edges (stem_r) and an R8 blend into the base. A round hub (hub_d) behind the pad spreads the load into the pad. Every outer edge is softened with soft_r.",
      1200, 900)
write("Front-StandBy.dc.html", "Front, landscape StandBy", "Concept 02 / front elevation", "Landscape StandBy",
      f"phone bottom clears post by {f1('land_gap')}\nand AirPods case by {f1('land_gap_pods')} mm",
      view_front(False),
      "Pad centre sits on the phone centre (magsafe_y = phone_h / 2), so the phone rotates into landscape on the same pad. Both landscape gaps are parameters (land_gap, land_gap_pods) and must stay above 0.",
      1200, 900)
write("Front-Portrait.dc.html", "Front, portrait", "Concept 03 / front elevation", "Portrait, floating",
      f"portrait_gap {f1('portrait_gap')} mm\nfloat_gap {P['float_gap']:.0f} mm",
      view_front(True),
      "float_gap lifts the pad so even the portrait phone hangs clear of the base. That gap is what makes the pad read as floating.",
      1200, 900)
write("Side-Profile.dc.html", "Side profile", "Concept 04 / right side elevation", "Side profile",
      f"stem_len {f1('stem_len')}  ·  pad_y {f1('pad_y')}\nphone CG stays inside the base",
      view_side(),
      "One straight stem leans back by pad_tilt. Its foot sits at stem_y; the pad centre lands at pad_y, still inside the 100 mm base, so the phone weight stays over the footprint.",
      1200, 900)
write("Top-Plan.dc.html", "Top plan", "Concept 05 / plan view", "Top plan",
      f"plate {P['plate_l']:.0f} × {P['plate_w']:.0f} × {P['plate_t']:.0f} steel  ≈ 224 g\nchannels {f1('cable_w')} wide",
      view_top(),
      "Watch post and AirPods cradle mirror about the stem (watch_x = -pods_x). Dashed: the steel plate pocket in the front half, and the underside cable channels that join at the back exit.",
      1200, 900)
write("Back-Cable-Exit.dc.html", "Back, cable exit", "Concept 06 / rear elevation", "One cable exit",
      f"exit_w = 3 × cable_d + 4 × clearance\n= {f1('exit_w')} mm",
      view_back(),
      "All three cables leave through one slot at the back centre. The MagSafe cable presses into an open groove (cable_g) down the back of the stem; the watch cable does the same down the post.",
      1200, 900)

canvas = {
    "v": 3,
    "createdOnFiles": {"v": 1, "at": "2026-11-28T12:00:00Z"},
    "title": "3-in-1 phone dock concept renders",
    "launch": {"view": "canvas"},
    "pages": [],
    "boards": {
        "Main.dc.html": {"x": 0, "y": 0, "w": 1440, "h": 900, "title": "01 Hero, three-quarter"},
        "Front-StandBy.dc.html": {"x": 1520, "y": 0, "w": 1200, "h": 900, "title": "02 Front, landscape StandBy"},
        "Front-Portrait.dc.html": {"x": 2800, "y": 0, "w": 1200, "h": 900, "title": "03 Front, portrait"},
        "Side-Profile.dc.html": {"x": 0, "y": 1020, "w": 1200, "h": 900, "title": "04 Side profile"},
        "Top-Plan.dc.html": {"x": 1280, "y": 1020, "w": 1200, "h": 900, "title": "05 Top plan"},
        "Back-Cable-Exit.dc.html": {"x": 2560, "y": 1020, "w": 1200, "h": 900, "title": "06 Back, cable exit"},
        "Rear-Structure.dc.html": {"x": 4080, "y": 0, "w": 1200, "h": 900, "title": "07 Rear three-quarter, stem and hub"},
    },
    "order": ["Main.dc.html", "Front-StandBy.dc.html", "Front-Portrait.dc.html", "Side-Profile.dc.html", "Top-Plan.dc.html", "Back-Cable-Exit.dc.html", "Rear-Structure.dc.html"],
    "notes": {
        "title": {"x": 0, "y": -300, "text": "Floating-pad 3-in-1 dock: concept views from the real parameters", "kind": "title1", "maxW": 4000},
        "cad": {"x": -560, "y": 0, "w": 460, "fill": "orange", "size": "m",
                "text": "What the renders changed in the CAD:\n1. Pad kept at puck_d + 2 x wall (63.4). A bigger pad hits the camera plateau: cam_gap is only 1.5 mm.\n2. float_gap 30 so the portrait phone floats 32.5 mm above the base.\n3. Watch post and AirPods cradle mirrored (watch_x = -pods_x) for a calm front view.\n4. Pill base (base_r = base_w / 2) with a 3 mm bottom chamfer as a shadow line.\n5. One back exit, cables in open grooves, no threading.\n6. Soft edges: soft_r 3 on every outer edge and where post and cradle meet the base.\n7. Stronger phone support: stem tapers 32 to 22, R8 blend into the base, round hub (hub_d 38) behind the pad."},
    },
    "designSystems": [],
}
with open(os.path.join(OUT, "project", "canvas.json"), "w") as f:
    json.dump(canvas, f, indent=1)
print("ok")
