"""Engineering drawing set (A3, first angle, mm) generated from params_model.py.

Run: python3 make_drawings.py <out_dir>  -> sheet1.svg .. sheetN.svg and drawings.html
Then print drawings.html to PDF (A3 landscape) with print_pdf.cjs.
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from params_model import evaluate

P = evaluate()
T = math.radians(P["pad_tilt"])
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

LW, LT, LC = 0.5, 0.25, 0.18     # visible, hidden/thin, centre line widths (mm)
INK = "#111"

def f(v, nd=2):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s

# ---------- geometry helpers (model mm) ----------
def round_poly(pts, radii, n=10):
    """Round polygon corners. radii: list (one per vertex) or number. Works for concave corners too."""
    if not isinstance(radii, (list, tuple)):
        radii = [radii] * len(pts)
    out = []
    N = len(pts)
    for i in range(N):
        A, Pp, C = pts[i - 1], pts[i], pts[(i + 1) % N]
        r = radii[i]
        if r <= 0:
            out.append(Pp); continue
        ux, uy = A[0] - Pp[0], A[1] - Pp[1]; lu = math.hypot(ux, uy); ux, uy = ux / lu, uy / lu
        vx, vy = C[0] - Pp[0], C[1] - Pp[1]; lv = math.hypot(vx, vy); vx, vy = vx / lv, vy / lv
        cosang = max(-1, min(1, ux * vx + uy * vy)); ang = math.acos(cosang)
        if ang < 1e-6 or abs(ang - math.pi) < 1e-6:
            out.append(Pp); continue
        t = r / math.tan(ang / 2)
        t = min(t, lu * 0.5, lv * 0.5)
        r2 = t * math.tan(ang / 2)
        T1 = (Pp[0] + ux * t, Pp[1] + uy * t); T2 = (Pp[0] + vx * t, Pp[1] + vy * t)
        bx, by = ux + vx, uy + vy; lb = math.hypot(bx, by); bx, by = bx / lb, by / lb
        d = r2 / math.sin(ang / 2)
        Cc = (Pp[0] + bx * d, Pp[1] + by * d)
        a1 = math.atan2(T1[1] - Cc[1], T1[0] - Cc[0]); a2 = math.atan2(T2[1] - Cc[1], T2[0] - Cc[0])
        da = a2 - a1
        while da > math.pi: da -= 2 * math.pi
        while da < -math.pi: da += 2 * math.pi
        for k in range(n + 1):
            a = a1 + da * k / n
            out.append((Cc[0] + r2 * math.cos(a), Cc[1] + r2 * math.sin(a)))
    return out

def rect(cx, cy, w, h):
    return [(cx - w/2, cy - h/2), (cx + w/2, cy - h/2), (cx + w/2, cy + h/2), (cx - w/2, cy + h/2)]

def circle_pts(cx, cy, r, n=72):
    return [(cx + r * math.cos(2*math.pi*i/n), cy + r * math.sin(2*math.pi*i/n)) for i in range(n)]

def ellipse_pts(cx, cy, rx, ry, n=72):
    return [(cx + rx * math.cos(2*math.pi*i/n), cy + ry * math.sin(2*math.pi*i/n)) for i in range(n)]

def pill_pts(l, w, n=36):
    r = w/2; hx = l/2 - r; pts = []
    for i in range(n+1):
        a = -math.pi/2 + math.pi*i/n; pts.append((hx + r*math.cos(a), r*math.sin(a)))
    for i in range(n+1):
        a = math.pi/2 + math.pi*i/n; pts.append((-hx + r*math.cos(a), r*math.sin(a)))
    return pts

def hull(pts):
    pts = sorted(set((round(x, 4), round(y, 4)) for x, y in pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

# ---------- sheet ----------
class Sheet:
    def __init__(self, num, total, title, scale_txt):
        self.num, self.total, self.title, self.scale_txt = num, total, title, scale_txt
        self.o = []
    def view(self, ox, oy, s):
        return View(self, ox, oy, s)
    def add(self, s): self.o.append(s)
    def text(self, x, y, s, size=3.5, anchor="start", weight="normal", rot=None):
        tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
        self.add(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" font-family="Arial, Helvetica, sans-serif" fill="{INK}"{tr}>{s}</text>')
    def frame(self):
        a = self.add
        a(f'<rect x="10" y="10" width="400" height="277" fill="none" stroke="{INK}" stroke-width="0.7"/>')
        # title block
        x0, y0, w, h = 230, 247, 180, 40
        a(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="0.5"/>')
        for yy in (y0 + 10, y0 + 20, y0 + 30):
            a(f'<line x1="{x0}" y1="{yy}" x2="{x0+w}" y2="{yy}" stroke="{INK}" stroke-width="0.25"/>')
        for xx in (x0 + 60, x0 + 120):
            a(f'<line x1="{xx}" y1="{y0+10}" x2="{xx}" y2="{y0+h}" stroke="{INK}" stroke-width="0.25"/>')
        self.text(x0 + 3, y0 + 7, f"3-IN-1 CHARGING DOCK: {self.title}", 4.2, weight="bold")
        rows = [("Drawn by: ____________", "Date: 28/11/2026", f"Sheet {self.num} of {self.total}"),
                ("Units: mm", f"Scale: {self.scale_txt} (A3)", "Projection: first angle"),
                ("Material: PLA + steel plate", "Tol. unless stated: ±0.2", "Drawing no: DOCK-0" + str(self.num))]
        for r, row in enumerate(rows):
            for c, t in enumerate(row):
                self.text(x0 + 3 + c * 60, y0 + 16.5 + r * 10, t, 3.2)
        # first-angle symbol (truncated cone)
        sx, sy = x0 - 30, y0 + 20
        a(f'<g stroke="{INK}" stroke-width="0.35" fill="none">'
          f'<circle cx="{sx+16}" cy="{sy}" r="5"/><circle cx="{sx+16}" cy="{sy}" r="2.5"/>'
          f'<path d="M{sx} {sy-5} L{sx+9} {sy-2.5} L{sx+9} {sy+2.5} L{sx} {sy+5} Z"/></g>')
    def svg(self):
        self.frame()
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">'
                '<rect width="420" height="297" fill="#fff"/>' + "".join(self.o) + "</svg>")

class View:
    def __init__(self, sh, ox, oy, s):
        self.sh, self.ox, self.oy, self.s = sh, ox, oy, s
    def p(self, x, y):
        return (self.ox + self.s * x, self.oy - self.s * y)
    def path(self, pts, closed=True, lw=LW, dash=None, fill="none"):
        q = [self.p(*pt) for pt in pts]
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in q) + (" Z" if closed else "")
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.sh.add(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"{ds}/>')
    def vis(self, pts, closed=True, fill="#fff"): self.path(pts, closed, LW, None, fill)
    def hid(self, pts, closed=True): self.path(pts, closed, LT, "1.6 0.8")
    def cl(self, a, b):
        self.path([a, b], False, LC, "6 1 1 1")
    def hatch(self, pts, spacing=2.0):
        """45 degree hatching inside a polygon (sheet space clip)."""
        q = [self.p(*pt) for pt in pts]
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in q) + " Z"
        cid = f"c{abs(hash(d)) % 10**8}"
        xs = [x for x, _ in q]; ys = [y for _, y in q]
        lines = []
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        k = x0 - (y1 - y0)
        while k < x1:
            lines.append(f'<line x1="{k:.2f}" y1="{y1:.2f}" x2="{k + (y1-y0):.2f}" y2="{y0:.2f}"/>')
            k += spacing
        self.sh.add(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
                    f'<g clip-path="url(#{cid})" stroke="{INK}" stroke-width="0.18">{"".join(lines)}</g>'
                    f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{LW}"/>')
    # ----- dimensions -----
    def _arrow(self, x, y, ang):
        L, W = 2.5, 0.8
        ax, ay = math.cos(ang), math.sin(ang)
        p1 = (x - L*ax + W*ay, y - L*ay - W*ax); p2 = (x - L*ax - W*ay, y - L*ay + W*ax)
        self.sh.add(f'<path d="M{x:.2f},{y:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z" fill="{INK}"/>')
    def dim(self, a, b, off, text, horizontal=None):
        """Linear dimension between model points a and b, offset (sheet mm) perpendicular."""
        A, B = self.p(*a), self.p(*b)
        if horizontal is True:
            y = min(A[1], B[1]) - off if off > 0 else max(A[1], B[1]) - off
            A2, B2 = (A[0], y), (B[0], y)
        elif horizontal is False:
            x = max(A[0], B[0]) + off if off > 0 else min(A[0], B[0]) + off
            A2, B2 = (x, A[1]), (x, B[1])
        else:
            dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
            A2, B2 = (A[0] + nx * off, A[1] + ny * off), (B[0] + nx * off, B[1] + ny * off)
        g = f'stroke="{INK}" stroke-width="0.18"'
        for P0, P1 in ((A, A2), (B, B2)):
            dx, dy = P1[0] - P0[0], P1[1] - P0[1]; L = math.hypot(dx, dy) or 1
            ex = (P1[0] + dx / L * 1.5, P1[1] + dy / L * 1.5)
            st = (P0[0] + dx / L * 0.8, P0[1] + dy / L * 0.8)
            self.sh.add(f'<line x1="{st[0]:.2f}" y1="{st[1]:.2f}" x2="{ex[0]:.2f}" y2="{ex[1]:.2f}" {g}/>')
        self.sh.add(f'<line x1="{A2[0]:.2f}" y1="{A2[1]:.2f}" x2="{B2[0]:.2f}" y2="{B2[1]:.2f}" {g}/>')
        ang = math.atan2(B2[1] - A2[1], B2[0] - A2[0])
        self._arrow(B2[0], B2[1], ang); self._arrow(A2[0], A2[1], ang + math.pi)
        mx, my = (A2[0] + B2[0]) / 2, (A2[1] + B2[1]) / 2
        deg = math.degrees(ang)
        if deg > 90: deg -= 180
        if deg <= -90: deg += 180
        nx, ny = math.sin(math.radians(deg)), -math.cos(math.radians(deg))
        self.sh.text(mx + nx * 1.2, my + ny * 1.2, text, 3.0, "middle", rot=deg)
    def leader(self, at, to, text, anchor="start"):
        A = self.p(*at); B = (A[0] + to[0], A[1] + to[1])
        g = f'stroke="{INK}" stroke-width="0.18"'
        ang = math.atan2(A[1] - B[1], A[0] - B[0])
        self.sh.add(f'<line x1="{B[0]:.2f}" y1="{B[1]:.2f}" x2="{A[0]:.2f}" y2="{A[1]:.2f}" {g}/>')
        self._arrow(A[0], A[1], ang)
        sh = 8 if anchor == "start" else -8
        self.sh.add(f'<line x1="{B[0]:.2f}" y1="{B[1]:.2f}" x2="{B[0]+sh:.2f}" y2="{B[1]:.2f}" {g}/>')
        self.sh.text(B[0] + sh + (1 if anchor == "start" else -1), B[1] + 1.1, text, 3.0, anchor)
    def angle(self, c, a1, a2, r, text):
        """Angle arc at model point c from direction a1 to a2 (radians, model coords)."""
        C = self.p(*c); R = r
        p1 = (C[0] + R * math.cos(-a1), C[1] + R * math.sin(-a1))
        p2 = (C[0] + R * math.cos(-a2), C[1] + R * math.sin(-a2))
        sweep = 0 if a2 > a1 else 1
        self.sh.add(f'<path d="M{p1[0]:.2f},{p1[1]:.2f} A{R},{R} 0 0 {sweep} {p2[0]:.2f},{p2[1]:.2f}" fill="none" stroke="{INK}" stroke-width="0.18"/>')
        am = -(a1 + a2) / 2
        self.sh.text(C[0] + (R + 3) * math.cos(am), C[1] + (R + 3) * math.sin(am) + 1, text, 3.0, "middle")
    def label(self, x, y, text):
        X, Y = self.p(x, y)
        self.sh.text(X, Y, text, 3.8, "middle", "bold")

# ---------- shared model shapes ----------
bt, bl, bw = P["base_t"], P["base_l"], P["base_w"]
WX, PX, FY = P["watch_x"], P["pods_x"], P["front_y"]
sr, fr = P["soft_r"], P["fillet_r"]
up = (math.sin(T), math.cos(T))     # in (Y, Z)
nf = (-math.cos(T), math.sin(T))    # pad normal, forward (Y, Z)
B = (P["pad_y"], P["pad_z"])
def yz(base, *terms):
    y, z = base
    for k, v in terms:
        y += k * v[0]; z += k * v[1]
    return (y, z)

def front_base(v):
    ch = P["base_chamfer"]
    pts = [(-bl/2 + ch, 0), (bl/2 - ch, 0), (bl/2, ch), (bl/2, bt), (-bl/2, bt), (-bl/2, ch)]
    v.vis(round_poly(pts, [0, 0, 0, sr, sr, 0]))

def front_post(v):
    r = P["post_d"]/2
    pts = [(WX - r - sr, bt), (WX - r, bt), (WX - r, P["post_h"]), (WX + r, P["post_h"]), (WX + r, bt), (WX + r + sr, bt)]
    v.vis(round_poly(pts, [0, sr, 3*fr, 3*fr, sr, 0]), closed=False, fill="#fff")

def front_cradle(v):
    x0, x1, zt = PX - P["cradle_l"]/2, PX + P["cradle_l"]/2, P["pods_top_z"]
    pts = [(x0 - sr, bt), (x0, bt), (x0, zt), (x1, zt), (x1, bt), (x1 + sr, bt)]
    v.vis(round_poly(pts, [0, sr, sr, sr, sr, 0]), closed=False, fill="#fff")

def stem_halfwidth(z):
    H = P["pad_z"] - bt
    return (P["stem_w_foot"] + (P["stem_w"] - P["stem_w_foot"]) * (z - bt) / H) / 2

# =========================================================
# SHEET 1: general arrangement, 1:2
# =========================================================
def sheet1():
    sh = Sheet(1, 4, "GENERAL ARRANGEMENT", "1:2")
    s = 0.5
    # ---- FRONT ----
    v = sh.view(225, 120, s)
    front_base(v)
    # stem visible below pad
    pad_ry = P["pad_d"]/2 * math.cos(T) + P["pad_t"] * math.sin(T) / 2
    pad_cz = P["pad_z"] + P["pad_t"] * math.sin(T) / 2
    zb = pad_cz - pad_ry
    stem = [(-stem_halfwidth(bt) - P["foot_blend_r"], bt), (-stem_halfwidth(bt), bt), (-stem_halfwidth(zb + 2), zb + 2),
            (stem_halfwidth(zb + 2), zb + 2), (stem_halfwidth(bt), bt), (stem_halfwidth(bt) + P["foot_blend_r"], bt)]
    v.vis(round_poly(stem, [0, P["foot_blend_r"], 0, 0, P["foot_blend_r"], 0]), closed=False)
    v.vis(ellipse_pts(0, pad_cz, P["pad_d"]/2, pad_ry))
    pc = P["pad_z"] + P["pad_t"] * math.sin(T)
    v.vis(ellipse_pts(0, pc, P["puck_pocket_d"]/2, P["puck_pocket_d"]/2 * math.cos(T)))
    front_post(v)
    v.vis(circle_pts(WX, P["watch_z"], P["watch_pocket_d"]/2))
    v.vis(rect(WX, P["chin_z"] - P["chin_t"]/2, P["chin_w"], P["chin_t"]))
    front_cradle(v)
    v.hid(round_poly(rect(PX, P["pods_floor_z"] + P["pods_well_d"]/2, P["well_l"], P["pods_well_d"]), 0), True)
    v.cl((0, -8), (0, 165)); v.cl((WX, bt - 4), (WX, P["post_h"] + 6)); v.cl((PX, bt - 4), (PX, P["pods_top_z"] + 6))
    v.cl((-bl/2 - 6, P["pad_z"]), (bl/2 + 6, P["pad_z"])); v.cl((WX - 20, P["watch_z"]), (WX + 20, P["watch_z"]))
    v.dim((-bl/2, 0), (bl/2, 0), -12, "220", True)
    v.dim((-bl/2, 0), (-bl/2, bt), -6, "22", False)
    v.dim((-bl/2, 0), (-bl/2, P["pad_z"]), -24, f"{f(P['pad_z'])}", False)
    v.dim((WX - P["post_d"]/2, 0), (WX - P["post_d"]/2, P["post_h"]), -14, f"{f(P['post_h'])}", False)
    v.dim((bl/2, 0), (bl/2, P["pods_top_z"]), 6, f"{f(P['pods_top_z'])}", False)
    v.dim((WX, P["post_h"]), (PX, P["post_h"]), 50, "110", True)
    v.leader((P["pad_d"]/2 * 0.7, pad_cz + pad_ry * 0.71), (20, -10), f"Ø{f(P['pad_d'])} PAD")
    v.label(0, -40, "FRONT")
    # ---- PLAN (first angle: below front) ----
    v = sh.view(225, 200, s)
    v.vis(pill_pts(bl, bw), fill="#fff")
    v.vis(round_poly(rect(PX, FY, P["cradle_l"], P["cradle_t"]), 2*P["wall"]))
    v.vis(round_poly(rect(PX, FY, P["well_l"], P["well_t"]), 2*P["wall"]))
    v.vis(circle_pts(WX, FY, P["post_d"]/2))
    flat = P["watch_face_y"]
    v.vis(rect(WX, flat - P["chin_d"]/2, P["chin_w"], P["chin_d"]))
    # stem, hub, pad seen from above (y is depth; plan y up = back)
    tc = P["stem_t"] / math.cos(T)
    stem_pl = hull([(-P["stem_w_foot"]/2, P["stem_y"]), (P["stem_w_foot"]/2, P["stem_y"]), (-P["stem_w_foot"]/2, P["stem_y"] + tc),
                    (P["stem_w_foot"]/2, P["stem_y"] + tc), (-P["stem_w"]/2, B[0] + P["stem_t"] * math.cos(T)), (P["stem_w"]/2, B[0] + P["stem_t"] * math.cos(T))])
    v.vis(stem_pl)
    hb = B[0] + P["hub_t"] * math.cos(T); sT = math.sin(T)
    v.vis(hull(ellipse_pts(0, B[0], P["hub_d"]/2, P["hub_d"]/2 * sT) + ellipse_pts(0, hb, P["hub_d"]/2, P["hub_d"]/2 * sT)))
    pf = B[0] - P["pad_t"] * math.cos(T)
    v.vis(hull(ellipse_pts(0, B[0], P["pad_d"]/2, P["pad_d"]/2 * sT) + ellipse_pts(0, pf, P["pad_d"]/2, P["pad_d"]/2 * sT)))
    v.cl((-bl/2 - 6, 0), (bl/2 + 6, 0)); v.cl((0, -bw/2 - 6), (0, bw/2 + 12))
    v.dim((bl/2, -bw/2), (bl/2, bw/2), 8, "100", False)
    v.leader((bl/2 - 15, bw/2 - 15), (14, -12), "R50 (FULL ROUND)")
    v.label(0, -bw/2 - 16, "PLAN")
    # ---- RIGHT SIDE: first angle puts the view from the right on the LEFT of the front view ----
    v = sh.view(62, 120, s)
    ch = P["base_chamfer"]
    v.vis(round_poly([(-bw/2 + ch, 0), (bw/2 - ch, 0), (bw/2, ch), (bw/2, bt), (-bw/2, bt), (-bw/2, ch)], [0, 0, 0, sr, sr, 0]))
    r = P["post_d"]/2
    post = [(FY - r, bt), (FY - r, P["post_h"]), (FY + r, P["post_h"]), (FY + r, bt)]
    v.vis(round_poly(post, [0, 3*fr, 3*fr, 0]), closed=False)
    v.vis(rect(flat - P["chin_d"]/2, P["chin_z"] - P["chin_t"]/2, P["chin_d"], P["chin_t"]))
    A = (P["stem_y"], bt); D = (P["stem_y"] + tc, bt)
    Bk = yz(B, (-P["stem_t"], nf))
    v.vis([A, B, Bk, D])
    hub = [yz(B, (P["hub_d"]/2, up)), yz(B, (P["hub_d"]/2, up), (-P["hub_t"], nf)), yz(B, (-P["hub_d"]/2, up), (-P["hub_t"], nf)), yz(B, (-P["hub_d"]/2, up))]
    v.vis(round_poly(hub, [0, sr, sr, 0]))
    pad = [yz(B, (P["pad_d"]/2, up)), yz(B, (P["pad_d"]/2, up), (P["pad_t"], nf)), yz(B, (-P["pad_d"]/2, up), (P["pad_t"], nf)), yz(B, (-P["pad_d"]/2, up))]
    v.vis(round_poly(pad, fr))
    cr = [(FY - P["cradle_t"]/2, bt), (FY - P["cradle_t"]/2, P["pods_top_z"]), (FY + P["cradle_t"]/2, P["pods_top_z"]), (FY + P["cradle_t"]/2, bt)]
    v.vis(round_poly(cr, [0, sr, sr, 0]), closed=False)
    v.cl(A, yz(A, (P["stem_len"] + 10, up)))
    v.cl((P["stem_y"], bt), (P["stem_y"], bt + 60))
    v.angle((P["stem_y"], bt), math.pi/2 - T, math.pi/2, 22, f"{f(P['pad_tilt'])}°")
    v.dim((-bw/2, 0), (bw/2, 0), -12, "100", True)
    v.dim((0, 0), (P["stem_y"], 0), -22, f"{f(P['stem_y'])}", True)
    v.dim((0, P["pad_z"]), B, 30, f"{f(P['pad_y'])}", True)
    v.label(0, -50, "RIGHT SIDE")
    # notes
    notes = ["NOTES", "1. All dimensions in mm, from published sources (not measured).",
             "2. Values are Fusion user parameters; see PARAMETERS.md.",
             f"3. Outer edges R{f(sr)}, stem edges R{f(P['stem_r'])}, stem blend R{f(P['foot_blend_r'])}.",
             f"4. Bottom edge chamfer {f(P['base_chamfer'])} x 45° (shadow line).",
             "5. Sheets 2 to 4 give feature detail."]
    for i, t in enumerate(notes):
        sh.text(305, 40 + i * 6.5, t, 3.3, weight="bold" if i == 0 else "normal")
    return sh

# =========================================================
# SHEET 2: base detail (plan with positions, underside, sections), 1:2
# =========================================================
def sheet2():
    sh = Sheet(2, 4, "BASE DETAIL", "1:2")
    s = 0.5
    # ---- PLAN with feature positions ----
    v = sh.view(100, 85, s)
    v.vis(pill_pts(bl, bw))
    v.vis(round_poly(rect(PX, FY, P["cradle_l"], P["cradle_t"]), 2*P["wall"]))
    v.vis(round_poly(rect(PX, FY, P["well_l"], P["well_t"]), 2*P["wall"]))
    v.vis(rect(PX, FY, P["plug_hole_w"], P["plug_hole_t"]))
    v.vis(circle_pts(WX, FY, P["post_d"]/2))
    tc = P["stem_t"] / math.cos(T)
    v.vis(rect(0, P["stem_y"] + tc/2, P["stem_w_foot"], tc))
    v.vis(rect(WX, P["w_hole_y"], P["plug_hole_t"], P["plug_hole_w"]))
    v.vis(rect(0, P["s_hole_y"], P["plug_hole_t"], P["plug_hole_w"]))
    v.cl((-bl/2 - 6, 0), (bl/2 + 6, 0)); v.cl((0, -bw/2 - 6), (0, bw/2 + 6))
    v.cl((WX, -bw/2 - 4), (WX, bw/2 + 4)); v.cl((PX, -bw/2 - 4), (PX, bw/2 + 4))
    v.dim((0, bw/2), (PX, bw/2), 6, f"{f(PX)}", True)
    v.dim((WX, bw/2), (0, bw/2), 6, f"{f(-WX)}", True)
    v.dim((bl/2, 0), (bl/2, FY), 8, f"{f(-FY)}", False)
    v.dim((PX - P["cradle_l"]/2, -bw/2), (PX + P["cradle_l"]/2, -bw/2), -8, f"{f(P['cradle_l'])}", True)
    v.dim((PX + P["cradle_l"]/2, FY - P["cradle_t"]/2), (PX + P["cradle_l"]/2, FY + P["cradle_t"]/2), 24, f"{f(P['cradle_t'])}", False)
    v.dim((-bl/2, 0), (-bl/2, P["stem_y"]), -8, f"{f(P['stem_y'])}", False)
    v.dim((-bl/2, 0), (-bl/2, P["s_hole_y"]), -16, f"{f(P['s_hole_y'], 3)}", False)
    v.leader((WX + P["post_d"]/2 * 0.7, FY - P["post_d"]/2 * 0.7), (-30, 14), f"Ø{f(P['post_d'])} POST", "end")
    v.leader((PX + P["well_l"]/2 - 3, FY + P["well_t"]/2 - 2), (8, -16), f"WELL {f(P['well_l'])} x {f(P['well_t'])}, R8")
    v.leader((P["plug_hole_t"]/2, P["s_hole_y"] + 4), (40, -16), f"2 HOLES {f(P['plug_hole_t'])} x {f(P['plug_hole_w'])} THRU")
    v.label(0, -bw/2 - 30, "PLAN (BASE FEATURES)")
    # ---- UNDERSIDE (viewed from below, mirrored left-right) ----
    v = sh.view(100, 205, s)
    m = lambda pts: [(-x, y) for x, y in pts]   # viewed from below: X mirrored
    ch = P["base_chamfer"]
    v.vis(pill_pts(bl, bw))
    v.vis(pill_pts(bl - 2*ch, bw - 2*ch), fill="none")
    v.vis(m(rect(0, P["plate_y"], P["plate_l"] + 2*P["clearance"], P["plate_w"] + 2*P["clearance"])))
    cw = P["cable_w"]; cy = P["chan_y"]
    chan = [(WX - cw/2, P["w_hole_y"]), (WX - cw/2, cy + cw/2), (PX + cw/2, cy + cw/2), (PX + cw/2, FY - cw/2),
            (PX - cw/2, FY - cw/2), (PX - cw/2, cy - cw/2), (P["exit_w"]/2, cy - cw/2), (P["exit_w"]/2, bw/2),
            (-P["exit_w"]/2, bw/2), (-P["exit_w"]/2, cy - cw/2), (WX + cw/2, cy - cw/2), (WX + cw/2, P["w_hole_y"])]
    v.vis(m(chan))
    v.vis(m(rect(PX, (FY - P["plug_hole_t"]/2 + FY + P["bend_r"]) / 2, cw, P["plug_hole_t"]/2 + P["bend_r"])))
    v.vis(m(rect(WX, P["w_hole_y"], P["plug_hole_t"], P["plug_hole_w"])))
    v.vis(m(rect(0, P["s_hole_y"], P["plug_hole_t"], P["plug_hole_w"])))
    v.vis(m(rect(PX, FY, P["plug_hole_w"], P["plug_hole_t"])))
    for sx in (-1, 1):
        for sy in (-1, 1):
            v.vis(circle_pts(sx * P["foot_x"], sy * P["foot_y"], P["foot_d"]/2))
    v.cl((-bl/2 - 6, 0), (bl/2 + 6, 0)); v.cl((0, -bw/2 - 6), (0, bw/2 + 6))
    v.dim((-(P["plate_l"]/2 + 0.5), -bw/2), ((P["plate_l"]/2 + 0.5), -bw/2), -8, f"{f(P['plate_l'] + 1)}", True)
    v.dim((-bl/2, P["plate_y"] - P["plate_w"]/2 - 0.5), (-bl/2, P["plate_y"] + P["plate_w"]/2 + 0.5), -6, f"{f(P['plate_w'] + 1)}", False)
    v.dim((bl/2, 0), (bl/2, P["plate_y"]), 6, f"{f(-P['plate_y'])}", False)
    v.dim((bl/2, 0), (bl/2, cy), 6, f"{f(cy)}", False)
    v.dim((-P["exit_w"]/2, bw/2), (P["exit_w"]/2, bw/2), 6, f"{f(P['exit_w'])}", True)
    v.dim((0, -bw/2), (P["foot_x"], -bw/2), -16, f"{f(P['foot_x'])}", True)
    v.leader((P["foot_x"] + 3.5, -P["foot_y"] - 3.5), (14, 12), f"4x Ø{f(P['foot_d'])} x {f(P['foot_pocket'])} DEEP")
    v.leader((30, cy + cw/2), (40, -22), f"CHANNELS {f(cw)} WIDE x {f(cw)} DEEP", "end")
    v.leader((20, P["plate_y"] - 8), (70, 6), f"PLATE POCKET {f(P['plate_t'] + P['clearance'])} DEEP")
    v.label(0, -bw/2 - 44, "UNDERSIDE (VIEWED FROM BELOW)")
    # ---- SECTION A-A (YZ at X=0) ----
    v = sh.view(300, 95, 0.75)
    secbase = [(-bw/2 + ch, 0), (bw/2 - ch, 0), (bw/2, ch), (bw/2, bt), (-bw/2, bt), (-bw/2, ch)]
    # material regions: base minus plate pocket and exit channel, drawn as polygons
    py0, py1 = P["plate_y"] - P["plate_w"]/2 - 0.5, P["plate_y"] + P["plate_w"]/2 + 0.5
    pz = P["plate_t"] + P["clearance"]
    ey0 = cy - cw/2
    sec = [(-bw/2 + ch, 0), (py0, 0), (py0, pz), (py1, pz), (py1, 0), (ey0, 0), (ey0, P["exit_h"]),
           (bw/2, P["exit_h"]), (bw/2, bt), (-bw/2, bt), (-bw/2, ch)]
    v.hatch(round_poly(sec, [0, 0, 0, 0, 0, 0, 0, 0, sr, sr, 0]))
    # drop hole through base (white gap)
    hy0, hy1 = P["s_hole_y"] - P["plug_hole_w"]/2, P["s_hole_y"] + P["plug_hole_w"]/2
    v.vis([(hy0, P["exit_h"]), (hy1, P["exit_h"]), (hy1, bt + 0.01), (hy0, bt + 0.01)], fill="#fff")
    v.dim((-bw/2, 0), (-bw/2, bt), -6, f"{f(bt)}", False)
    v.dim((py0, pz), (py0, bt), -4, f"{f(P['plate_skin'])}", False)
    v.dim((py1, 0), (py1, pz), 4, f"{f(pz)}", False)
    v.dim((bw/2, 0), (bw/2, P["exit_h"]), 6, f"{f(P['exit_h'])}", False)
    v.dim((hy0, bt), (hy1, bt), 6, f"{f(P['plug_hole_w'])}", True)
    v.label(0, -16, "SECTION A-A (X = 0, BASE ONLY)")
    # ---- SECTION B-B (YZ at X = pods_x): cradle, well, plug shaft, bend pocket ----
    v = sh.view(300, 190, 0.75)
    y0, y1 = FY - P["cradle_t"]/2, FY + P["cradle_t"]/2
    w0, w1 = FY - P["well_t"]/2, FY + P["well_t"]/2
    s0, s1 = FY - P["plug_hole_t"]/2, FY + P["plug_hole_t"]/2
    b1 = FY + P["bend_r"]
    zf, zt, rh = P["pods_floor_z"], P["pods_top_z"], P["relief_h"]
    ch = P["base_chamfer"]
    left = [(-bw/2 + ch, 0), (s0, 0), (s0, zf), (w0, zf), (w0, zt), (y0, zt), (y0, bt), (-bw/2, bt), (-bw/2, ch)]
    right = [(b1, cw), (b1, rh), (s1, rh), (s1, zf), (w1, zf), (w1, zt), (y1, zt), (y1, bt), (bw/2, bt), (bw/2, ch),
             (bw/2 - ch, 0), (cy + cw/2, 0), (cy + cw/2, cw)]
    v.hatch(left); v.hatch(right)
    v.cl((FY, -4), (FY, zt + 8))
    v.dim((bw/2, 0), (bw/2, zf), 8, f"{f(zf)}", False)
    v.dim((bw/2, 0), (bw/2, zt), 18, f"{f(zt)}", False)
    v.dim((cy + cw/2, 0), (cy + cw/2, cw), 4, f"{f(cw)}", False)
    v.dim((s0, rh), (s0, 0), -10, f"{f(rh)}", False)
    v.dim((w0, zt), (w1, zt), 6, f"{f(P['well_t'])}", True)
    v.dim((s0, zf), (s1, zf), -4, f"{f(P['plug_hole_t'])}", True)
    v.dim((s1, 0), (b1, 0), -6, f"{f(b1 - s1)}", True)
    v.label(0, -18, "SECTION B-B (X = 55, AIRPODS CRADLE)")
    sh.text(240, 232, f"Section B-B runs along channel C. Bend pocket width {f(cw)}. Plug shaft {f(P['plug_hole_w'])} x {f(P['plug_hole_t'])} through.", 3.0)
    sh.text(240, 238, "Section views not to the 1:2 sheet scale: 3:4.", 3.0)
    return sh

# =========================================================
# SHEET 3: stem, hub and pad, 1:1
# =========================================================
def sheet3():
    sh = Sheet(3, 4, "STEM, HUB AND PAD", "1:1")
    s = 1.0
    # ---- SIDE PROFILE (section at X = 0) ----
    v = sh.view(70 - P["stem_y"], 230, s)
    tc = P["stem_t"] / math.cos(T)
    A = (P["stem_y"], bt); D = (P["stem_y"] + tc, bt)
    Bk = yz(B, (-P["stem_t"], nf))
    v.vis([(A[0] - 18, bt), (D[0] + 22, bt)], closed=False)    # base top line (reference)
    stem = [A, B, Bk, D]
    v.vis(stem)
    hub = [yz(B, (P["hub_d"]/2, up)), yz(B, (P["hub_d"]/2, up), (-P["hub_t"], nf)), yz(B, (-P["hub_d"]/2, up), (-P["hub_t"], nf)), yz(B, (-P["hub_d"]/2, up))]
    v.vis(round_poly(hub, [0, sr, sr, 0]))
    pad = [yz(B, (P["pad_d"]/2, up)), yz(B, (P["pad_d"]/2, up), (P["pad_t"], nf)), yz(B, (-P["pad_d"]/2, up), (P["pad_t"], nf)), yz(B, (-P["pad_d"]/2, up))]
    v.vis(round_poly(pad, fr))
    pk = P["puck_pocket_d"]/2
    v.hid([yz(B, (pk, up), (P["pad_t"], nf)), yz(B, (pk, up), (P["pad_skin"], nf)), yz(B, (-pk, up), (P["pad_skin"], nf)), yz(B, (-pk, up), (P["pad_t"], nf))], False)
    h0, h1 = P["mag_hole_r"] - P["plug_hole_t"]/2, P["mag_hole_r"] + P["plug_hole_t"]/2
    L = P["pad_skin"] + P["stem_t"] + 1
    v.hid([yz(B, (-h0, up), (P["pad_skin"], nf)), yz(B, (-h0, up), (P["pad_skin"] - L, nf)), yz(B, (-h1, up), (P["pad_skin"] - L, nf)), yz(B, (-h1, up), (P["pad_skin"], nf))])
    g0 = yz(Bk, (-h0, up)); 
    v.hid([yz(A, (0, up), (-(P["stem_t"] - P["cable_g"]), nf)), yz(B, (-h0, up), (-(P["stem_t"] - P["cable_g"]), nf))], False)
    v.cl(A, yz(A, (P["stem_len"] + 40, up)))
    v.cl((A[0], bt), (A[0], bt + 70))
    v.cl(yz(B, (-12, nf)), yz(B, (20, nf)))
    v.angle(A, math.pi/2 - T, math.pi/2, 45, f"{f(P['pad_tilt'])}°")
    v.dim(A, B, -14, f"{f(P['stem_len'])}")
    v.dim(A, D, -10, f"{f(tc)}", True)
    v.dim(yz(B, (-50, up)), yz(B, (-50, up), (-P["stem_t"], nf)), 0, f"{f(P['stem_t'])}")
    v.dim(yz(B, (P["pad_d"]/2, up)), yz(B, (P["pad_d"]/2, up), (P["pad_t"], nf)), 6, f"{f(P['pad_t'])}")
    v.dim(yz(B, (P["hub_d"]/2, up)), yz(B, (P["hub_d"]/2, up), (-P["hub_t"], nf)), -6, f"{f(P['hub_t'])}")
    v.dim(yz(B, (-P["pad_d"]/2, up)), yz(B, (P["pad_d"]/2, up)), 30, f"Ø{f(P['pad_d'])}")
    v.dim(yz(B, (-P["hub_d"]/2, up), (-P["hub_t"], nf)), yz(B, (P["hub_d"]/2, up), (-P["hub_t"], nf)), -16, f"Ø{f(P['hub_d'])}")
    v.leader(yz(B, (-pk + 6, up), (P["pad_skin"], nf)), (22, 6), f"POCKET Ø{f(P['puck_pocket_d'])} x {f(P['puck_t'])} DEEP")
    v.leader(yz(B, (-P["mag_hole_r"], up), (P["pad_skin"] - L, nf)), (-18, 10), f"HOLE {f(P['plug_hole_w'])} x {f(P['plug_hole_t'])}", "end")
    v.leader(yz(A, (40, up), (-P["stem_t"] + P["cable_g"]/2, nf)), (-16, 14), f"GROOVE {f(P['cable_g'])} x {f(P['cable_g'])}", "end")
    v.leader((A[0], bt), (-20, -8), f"BLEND R{f(P['foot_blend_r'])}", "end")
    v.text = None
    sh.text(20, 26, "SIDE PROFILE AT X = 0 (front of dock to the left)", 3.8, weight="bold")
    sh.text(20, 32, f"Pad centre (B): Y {f(P['pad_y'], 3)}, Z {f(P['pad_z'], 3)} from origin.", 3.2)
    # ---- FRONT VIEW of stem, hub and pad ----
    v = sh.view(300, 230, s)
    zc = P["pad_z"]
    v.vis([(-60, bt), (60, bt)], closed=False)
    stem = [(-P["stem_w_foot"]/2 - P["foot_blend_r"], bt), (-P["stem_w_foot"]/2, bt), (-P["stem_w"]/2, zc), (P["stem_w"]/2, zc),
            (P["stem_w_foot"]/2, bt), (P["stem_w_foot"]/2 + P["foot_blend_r"], bt)]
    v.vis(round_poly(stem, [0, P["foot_blend_r"], 0, 0, P["foot_blend_r"], 0]), closed=False)
    ry = math.cos(T)
    v.vis(ellipse_pts(0, zc, P["pad_d"]/2, P["pad_d"]/2 * ry))
    v.vis(ellipse_pts(0, zc, P["puck_pocket_d"]/2, P["puck_pocket_d"]/2 * ry))
    v.hid(ellipse_pts(0, zc, P["hub_d"]/2, P["hub_d"]/2 * ry))
    zh = zc - P["mag_hole_r"] * ry
    v.vis(rect(0, zh, P["plug_hole_w"], P["plug_hole_t"] * ry))
    v.cl((0, bt - 6), (0, zc + 40)); v.cl((-40, zc), (40, zc))
    v.dim((-P["stem_w_foot"]/2, bt), (P["stem_w_foot"]/2, bt), -10, f"{f(P['stem_w_foot'])}", True)
    v.dim((-P["plug_hole_w"]/2, zh), (P["plug_hole_w"]/2, zh), -8, f"{f(P['plug_hole_w'])}", True)
    v.dim((P["pad_d"]/2, zc), (P["pad_d"]/2, zh), 12, f"{f(P['mag_hole_r'])} ALONG PAD", False)
    v.leader((P["stem_w_foot"]/2 - 2, bt + 30), (16, 0), f"STEM EDGES R{f(P['stem_r'])}")
    v.leader((-P["hub_d"]/2 * 0.7, zc + P["hub_d"]/2 * ry * 0.7), (-20, -12), f"HUB Ø{f(P['hub_d'])} (BEHIND)", "end")
    sh.text(225, 26, "FRONT VIEW (pad face foreshortened by 15° tilt)", 3.8, weight="bold")
    sh.text(225, 32, f"Pad rims R{f(fr)}. Hub back edge R{f(sr)}. Taper: {f(P['stem_w_foot'])} at base top to {f(P['stem_w'])} at Z {f(zc, 3)}.", 3.2)
    return sh

# =========================================================
# SHEET 4: watch post and chin rest, 1:1
# =========================================================
def sheet4():
    sh = Sheet(4, 4, "WATCH POST AND CHIN REST", "3:2")
    s = 1.5
    r = P["post_d"]/2
    zt = P["post_h"]; zw = P["watch_z"]; pr = P["watch_pocket_d"]/2
    # ---- FRONT ----
    v = sh.view(110, 215, s)
    v.vis([(-45, bt), (45, bt)], closed=False)
    pts = [(-r - sr, bt), (-r, bt), (-r, zt), (r, zt), (r, bt), (r + sr, bt)]
    v.vis(round_poly(pts, [0, sr, 3*fr, 3*fr, sr, 0]), closed=False)
    v.vis(circle_pts(0, zw, pr))
    v.hid(circle_pts(0, zw, P["watch_d"]/2 - 4))
    v.vis(rect(0, P["chin_z"] - P["chin_t"]/2, P["chin_w"], P["chin_t"]))
    v.hid(rect(0, P["w_hole_z"], P["plug_hole_w"], P["plug_hole_t"]))
    v.cl((0, bt - 6), (0, zt + 8)); v.cl((-r - 8, zw), (r + 8, zw))
    v.dim((-r, bt), (r, bt), -10, f"Ø{f(P['post_d'])}", True)
    v.dim((-pr, zw), (pr, zw), 0, f"Ø{f(P['watch_pocket_d'])}", True)
    v.dim((-P["chin_w"]/2, P["chin_z"] - P["chin_t"]), (P["chin_w"]/2, P["chin_z"] - P["chin_t"]), -5, f"{f(P['chin_w'])}", True)
    v.dim((r, bt), (r, zt), 14, f"{f(zt - bt)} ABOVE BASE", False)
    v.leader((-r + 1.5, zt - 1.5), (-14, -10), f"R{f(3*fr)}", "end")
    v.leader((r + 1, bt + 1), (12, 8), f"BLEND R{f(sr)}")
    v.label(0, bt - 30, "FRONT")
    # ---- SECTION C-C (YZ through post centre) ----
    v = sh.view(300 - FY * 1.5, 215, s)
    yf, yb = FY - r, FY + r
    face = P["watch_face_y"]; floor = face + P["watch_t"]
    cz0, cz1 = P["chin_z"] - P["chin_t"], P["chin_z"]
    hz0, hz1 = P["w_hole_z"] - P["plug_hole_t"]/2, P["w_hole_z"] + P["plug_hole_t"]/2
    g = P["cable_g"]
    sec = [(yf, bt), (yf, cz0), (face - P["chin_d"], cz0), (face - P["chin_d"], cz1), (yf, cz1),
           (yf, zw - pr), (floor, zw - pr), (floor, hz0), (yb - g, hz0), (yb - g, bt)]
    v.hatch(sec)
    top = [(yf, hz1), (yf, zw + pr), (floor, zw + pr), (floor, hz1)]
    top = [(floor, hz1), (floor, zw + pr), (yf, zw + pr), (yf, zt), (yb, zt), (yb, hz1)]
    v.hatch(round_poly(top, [0, 0, 0, 3*fr, 3*fr, 0]))
    v.vis([(yf - 20, bt), (yb + 20, bt)], closed=False)
    v.vis([(yb - g, bt), (yb - g, hz0)], closed=False)
    v.cl((FY, bt - 6), (FY, zt + 8)); v.cl((yf - 14, zw), (yb + 8, zw))
    v.dim((face, zt), (floor, zt), 8, f"{f(P['watch_t'])}", True)
    v.dim((face - P["chin_d"], cz0), (face, cz0), -6, f"{f(P['chin_d'])}", True)
    v.dim((yb, bt), (yb, zw), 22, f"{f(zw - bt)}", False)
    v.dim((yb, bt), (yb, P["chin_z"]), 32, f"{f(P['chin_z'] - bt)}", False)
    v.dim((yb, hz0), (yb, hz1), 6, f"{f(P['plug_hole_t'])}", False)
    v.dim((yb - g, bt - 2), (yb, bt - 2), -8, f"{f(g)}", True)
    v.dim((face - P["chin_d"], cz0), (face - P["chin_d"], cz1), -6, f"{f(P['chin_t'])}", False)
    v.leader((floor + 6, hz1), (30, -40), f"HOLE {f(P['plug_hole_w'])} WIDE x {f(P['plug_hole_t'])}, TO BACK")
    v.leader((yb - g/2, bt + 6), (8, 22), f"OPEN GROOVE {f(g)} WIDE")
    v.label(FY, bt - 30, "SECTION C-C (X = -55)")
    sh.text(20, 26, "WATCH POST, CENTRE X -55, Y -15 (from origin). Heights from table.", 3.8, weight="bold")
    sh.text(20, 32, f"Puck face plane at Y {f(P['watch_face_y'])}. Pocket cut through to the front of the post.", 3.2)
    sh.text(20, 38, f"Chin rest top at Z {f(P['chin_z'])} = watch_z - watch case width / 2 ({f(P['watch_case_w'])} / 2).", 3.2)
    return sh

sheets = [sheet1(), sheet2(), sheet3(), sheet4()]
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:420mm 297mm;margin:0}body{margin:0}'
        'svg{display:block;page-break-after:always}</style></head><body>']
for i, s_ in enumerate(sheets, 1):
    svg = s_.svg()
    open(os.path.join(OUT, f"sheet{i}.svg"), "w").write(svg)
    html.append(svg)
html.append("</body></html>")
open(os.path.join(OUT, "drawings.html"), "w").write("".join(html))
print("ok", len(sheets))
