"""Blueprint booklet, steps 14 to 21: to-scale sketch drawings on a mm grid, every corner's
coordinates, every dimension as 'parameter = value', numbered click pins, and drawn copies of
Fusion's dialogs with every box filled in. Original design (100 parameters).
Run: python3 make_booklet3.py <out_dir>
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
p2 = os.path.join(HERE, "make_booklet2.py")
src = open(p2).read(); src = src[:src.index("pages = []")]
OUT = sys.argv[1]; argv0 = sys.argv
ns = {"__file__": p2, "__name__": "x"}; sys.argv = [p2, OUT]; exec(compile(src, p2, "exec"), ns); sys.argv = argv0
P, v3d, D, esc = ns["P"], ns["v3d"], ns["D"], ns["esc"]
WX, PX, FY, bt = ns["WX"], ns["PX"], ns["FY"], ns["bt"]
plane_overlay = ns["plane_overlay"]
T = math.radians(P["pad_tilt"])
W, H = 1600, 1131
ACC, ACC_D, INK, MUTED, PURPLE, GRID = "#F28C18", "#B35F00", "#1B1B1E", "#6B6862", "#8E5CC9", "#E3E1DC"
def f2(x): return f"{x:.2f}"

# ---------------------------------------------------------------- blueprint canvas
class BP:
    def __init__(self, x0, y0, w, h, umin, umax, vmin, vmax, hname, vname, step=5, mirror=False):
        self.o = []
        s = min(w / (umax - umin), h / (vmax - vmin))
        self.s = s; self.mirror = mirror
        self.ox = x0 + (w - s * (umax - umin)) / 2 - s * umin if not mirror else x0 + (w - s * (umax - umin)) / 2 + s * umax
        self.oy = y0 + (h - s * (vmax - vmin)) / 2 + s * vmax
        self.b = (umin, umax, vmin, vmax); self.step = step; self.hname, self.vname = hname, vname
    def p(self, u, v):
        return ((self.ox - self.s * u) if self.mirror else (self.ox + self.s * u), self.oy - self.s * v)
    def grid(self):
        umin, umax, vmin, vmax = self.b; st = self.step
        u = math.floor(umin / st) * st
        while u <= umax + 1e-9:
            X, _ = self.p(u, 0); Y0 = self.p(0, vmin)[1]; Y1 = self.p(0, vmax)[1]
            major = abs(u / (2 * st) - round(u / (2 * st))) < 1e-6
            self.o.append(f'<line x1="{X:.1f}" y1="{Y0:.1f}" x2="{X:.1f}" y2="{Y1:.1f}" stroke="{"#CFCBC4" if major else GRID}" stroke-width="{1.2 if major else 0.7}"/>')
            if major: self.o.append(f'<text x="{X:.1f}" y="{Y0 + 18:.1f}" font-size="13" fill="{MUTED}" text-anchor="middle" font-family="Arial">{u:g}</text>')
            u += st
        v = math.floor(vmin / st) * st
        while v <= vmax + 1e-9:
            Y = self.p(0, v)[1]; X0 = self.p(umin, 0)[0]; X1 = self.p(umax, 0)[0]
            major = abs(v / (2 * st) - round(v / (2 * st))) < 1e-6
            self.o.append(f'<line x1="{X0:.1f}" y1="{Y:.1f}" x2="{X1:.1f}" y2="{Y:.1f}" stroke="{"#CFCBC4" if major else GRID}" stroke-width="{1.2 if major else 0.7}"/>')
            if major: self.o.append(f'<text x="{min(X0, X1) - 8:.1f}" y="{Y + 4:.1f}" font-size="13" fill="{MUTED}" text-anchor="end" font-family="Arial">{v:g}</text>')
            v += st
        X0, Y0 = self.p(umin, vmin); X1, Y1 = self.p(umax, vmax)
        self.o.append(f'<text x="{(X0 + X1) / 2:.1f}" y="{Y0 + 40:.1f}" font-size="15" font-weight="700" fill="{MUTED}" text-anchor="middle" font-family="Arial">{self.hname}</text>')
        self.o.append(f'<text x="{min(X0, X1) - 46:.1f}" y="{(Y0 + Y1) / 2:.1f}" font-size="15" font-weight="700" fill="{MUTED}" text-anchor="middle" font-family="Arial" transform="rotate(-90 {min(X0, X1) - 46:.1f} {(Y0 + Y1) / 2:.1f})">{self.vname}</text>')
        if umin <= 0 <= umax and vmin <= 0 <= vmax:
            X, Y = self.p(0, 0)
            self.o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="2.5" fill="{INK}"/>')
            self.o.append(f'<text x="{X + 10:.1f}" y="{Y + 22:.1f}" font-size="13" font-weight="700" fill="{INK}" font-family="Arial">origin</text>')
    def poly(self, pts, stroke=PURPLE, fill="none", w=2.4, closed=False, dash=None):
        q = [self.p(*pt) for pt in pts]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in q) + (" Z" if closed else "")
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"{ds}/>')
    def new(self, pts):
        self.poly(pts, ACC_D, "#FFD7A3", 3, True)
    def grey(self, pts):
        self.poly(pts, "#8E8A84", "#E2DFDA", 1.6, True)
    def corner(self, pt, label, dx=10, dy=-10, anchor="start"):
        X, Y = self.p(*pt)
        self.o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="5" fill="{ACC_D}"/>')
        self.o.append(f'<rect x="{X + dx - (0 if anchor == "start" else 7.6 * len(label)) - 4:.1f}" y="{Y + dy - 15:.1f}" width="{7.6 * len(label) + 8:.1f}" height="21" rx="4" fill="#fff" stroke="#E2DFDA"/>')
        self.o.append(f'<text x="{X + dx:.1f}" y="{Y + dy:.1f}" font-size="14" fill="{INK}" text-anchor="{anchor}" font-family="Consolas, monospace">{esc(label)}</text>')
    def arrow(self, x, y, ang, col):
        L, Wd = 11, 4
        ax, ay = math.cos(ang), math.sin(ang)
        p1 = (x - L * ax + Wd * ay, y - L * ay - Wd * ax); p2 = (x - L * ax - Wd * ay, y - L * ay + Wd * ax)
        self.o.append(f'<path d="M{x:.1f},{y:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{col}"/>')
    def dim(self, a, b, off, text, col="#1F5FBF"):
        """Aligned dimension a->b offset (px) to the left of direction a->b."""
        A, B = self.p(*a), self.p(*b)
        dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy) or 1
        nx, ny = dy / L, -dx / L
        A2 = (A[0] + nx * off, A[1] + ny * off); B2 = (B[0] + nx * off, B[1] + ny * off)
        for P0, P1 in ((A, A2), (B, B2)):
            self.o.append(f'<line x1="{P0[0]:.1f}" y1="{P0[1]:.1f}" x2="{P1[0] + nx * 6 * (1 if off > 0 else -1):.1f}" y2="{P1[1] + ny * 6 * (1 if off > 0 else -1):.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
        self.o.append(f'<line x1="{A2[0]:.1f}" y1="{A2[1]:.1f}" x2="{B2[0]:.1f}" y2="{B2[1]:.1f}" stroke="{col}" stroke-width="1.6"/>')
        ang = math.atan2(B2[1] - A2[1], B2[0] - A2[0])
        self.arrow(B2[0], B2[1], ang, col); self.arrow(A2[0], A2[1], ang + math.pi, col)
        mx, my = (A2[0] + B2[0]) / 2 + nx * 16 * (1 if off >= 0 else -1), (A2[1] + B2[1]) / 2 + ny * 16 * (1 if off >= 0 else -1)
        deg = math.degrees(ang)
        if deg > 90: deg -= 180
        if deg <= -90: deg += 180
        tw = 8.2 * len(text) + 12
        self.o.append(f'<g transform="rotate({deg:.1f} {mx:.1f} {my:.1f})"><rect x="{mx - tw / 2:.1f}" y="{my - 13:.1f}" width="{tw:.1f}" height="22" rx="5" fill="#EAF1FB" stroke="{col}"/>'
                      f'<text x="{mx:.1f}" y="{my + 3:.1f}" font-size="14" font-weight="700" fill="{col}" text-anchor="middle" font-family="Consolas, monospace">{esc(text)}</text></g>')
    def pin(self, n, pt, text, dx=60, dy=-40):
        X, Y = self.p(*pt); TX, TY = X + dx, Y + dy
        self.o.append(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{TX:.1f}" y2="{TY:.1f}" stroke="{ACC}" stroke-width="2.5"/>')
        self.o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="6" fill="{ACC}" stroke="#fff" stroke-width="2"/>')
        self.o.append(f'<circle cx="{TX:.1f}" cy="{TY:.1f}" r="15" fill="{ACC}"/><text x="{TX:.1f}" y="{TY + 6:.1f}" font-size="17" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{n}</text>')
        if text:
            anchor = "start" if dx >= 0 else "end"
            tx = TX + (20 if dx >= 0 else -20)
            tw = 8.0 * len(text) + 10
            self.o.append(f'<rect x="{(tx - 5) if dx >= 0 else (tx - tw + 5):.1f}" y="{TY - 13:.1f}" width="{tw:.1f}" height="24" rx="5" fill="#FFF4E3" stroke="#F5C27A"/>')
            self.o.append(f'<text x="{tx:.1f}" y="{TY + 4:.1f}" font-size="14.5" fill="{INK}" text-anchor="{anchor}" font-family="Arial">{esc(text)}</text>')
    def label(self, pt, text, col=MUTED, size=15, anchor="middle", weight="700"):
        X, Y = self.p(*pt)
        self.o.append(f'<text x="{X:.1f}" y="{Y:.1f}" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}" font-family="Arial">{esc(text)}</text>')
    def svg(self):
        BP.n = getattr(BP, "n", 0) + 1
        cid = f"bpclip{BP.n}"
        return (f'<clipPath id="{cid}"><rect x="28" y="188" width="1002" height="914" rx="12"/></clipPath>'
                f'<g clip-path="url(#{cid})">' + "".join(self.o) + "</g>")

def arc_pts(c, r, a0, a1, n=10):
    return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

# ---------------------------------------------------------------- Fusion dialog mock
def dialog(x, y, title, rows, w=520):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{50 + 46 * len(rows) + 56}" rx="8" fill="#F5F5F5" stroke="#BDBDBD" stroke-width="1.5"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="#3C3C3C"/><rect x="{x}" y="{y + 30}" width="{w}" height="10" fill="#3C3C3C"/>',
         f'<text x="{x + 16}" y="{y + 27}" font-size="17" font-weight="700" fill="#fff" font-family="Arial">{esc(title)}</text>']
    yy = y + 58
    for lab, val, typed in rows:
        o.append(f'<text x="{x + 18}" y="{yy + 19}" font-size="17" fill="#333" font-family="Arial">{esc(lab)}</text>')
        bx, bw = x + 200, w - 220
        o.append(f'<rect x="{bx}" y="{yy}" width="{bw}" height="30" rx="4" fill="{"#FFF1DE" if typed else "#fff"}" stroke="{ACC if typed else "#BDBDBD"}" stroke-width="{2 if typed else 1}"/>')
        o.append(f'<text x="{bx + 10}" y="{yy + 21}" font-size="16" fill="{ACC_D if typed else "#333"}" font-weight="{700 if typed else 400}" font-family="{"Consolas, monospace" if typed else "Arial"}">{esc(val)}</text>')
        yy += 46
    o.append(f'<rect x="{x + w - 210}" y="{yy + 6}" width="90" height="34" rx="4" fill="#0696D7"/><text x="{x + w - 165}" y="{yy + 29}" font-size="16" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">OK</text>')
    o.append(f'<rect x="{x + w - 108}" y="{yy + 6}" width="90" height="34" rx="4" fill="#fff" stroke="#BDBDBD"/><text x="{x + w - 63}" y="{yy + 29}" font-size="16" fill="#333" text-anchor="middle" font-family="Arial">Cancel</text>')
    o.append(f'<text x="{x + 18}" y="{yy + 66}" font-size="14" fill="{MUTED}" font-family="Arial">Orange boxes: type exactly this (Fusion shows the number after Tab).</text>')
    return "".join(o)

# ---------------------------------------------------------------- page shell
def shell(code, title, stage, left_svg, steps, check=None, right_extra=""):
    bw = max(130, 44 + 30 * len(code))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="0" y="0" width="{W}" height="10" fill="{ACC}"/>',
         f'<rect x="30" y="30" width="{bw}" height="96" rx="18" fill="{INK}"/><text x="{30 + bw / 2}" y="98" font-size="{56 if len(code) < 5 else 44}" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{code}</text>',
         f'<text x="{50 + bw}" y="74" font-size="36" font-weight="700" fill="{INK}" font-family="Arial">{esc(title)}</text>',
         f'<text x="{52 + bw}" y="108" font-size="19" fill="{MUTED}" font-family="Arial">{esc(stage)}</text>',
         f'<rect x="24" y="140" width="1010" height="966" rx="14" fill="#FBFAF8" stroke="#E2DFDA" stroke-width="2"/>', left_svg]
    x0, y = 1060, 160
    for i, t in enumerate(steps, 1):
        words, lines, cur = t.split(), [], ""
        for w_ in words:
            if len(cur) + len(w_) + 1 > 44: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        o.append(f'<circle cx="{x0 + 15}" cy="{y + 1}" r="15" fill="{ACC}"/><text x="{x0 + 15}" y="{y + 7}" font-size="16" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{i}</text>')
        for j, ln in enumerate(lines):
            o.append(f'<text x="{x0 + 40}" y="{y + 7 + j * 23}" font-size="18" fill="{INK}" font-family="Arial">{esc(ln)}</text>')
        y += 23 * len(lines) + 16
    o.append(right_extra)
    if check:
        words, lines, cur = check.split(), [], ""
        for w_ in words:
            if len(cur) + len(w_) + 1 > 50: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        h = 40 + 22 * len(lines)
        o.append(f'<rect x="{x0}" y="{1100 - h}" width="{W - x0 - 24}" height="{h}" rx="10" fill="#E9F6EC" stroke="#8CC79A" stroke-width="2"/>')
        o.append(f'<text x="{x0 + 14}" y="{1100 - h + 26}" font-size="16" font-weight="700" fill="#1F6B33" font-family="Arial">CHECK</text>')
        for j, ln in enumerate(lines):
            o.append(f'<text x="{x0 + 14}" y="{1100 - h + 50 + j * 22}" font-size="16" fill="#1F6B33" font-family="Arial">{esc(ln)}</text>')
    o.append(f'<text x="{W - 24}" y="{H - 8}" font-size="13" fill="{MUTED}" text-anchor="end" font-family="Arial">3-in-1 dock blueprint booklet · original design, 100 parameters</text></svg>')
    return "".join(o)

def banner(text, x=40, y=150):
    return f'<rect x="{x}" y="{y}" width="{11 * len(text) + 24}" height="34" rx="8" fill="{INK}"/><text x="{x + 12}" y="{y + 23}" font-size="17" font-weight="700" fill="#fff" font-family="Arial">{esc(text)}</text>'

def img3d(v, x=40, y=190, w=980, h=900):
    kind, vw, vh, body = v
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid meet">{body}</svg>'

# ---------------------------------------------------------------- geometry (post section, YZ at X = -55)
r = P["post_d"] / 2; yf, yb = FY - r, FY + r
face, floor = P["watch_face_y"], P["watch_face_y"] + P["watch_t"]
zt, zw, pr = P["post_h"], P["watch_z"], P["watch_pocket_d"] / 2
c0, c1 = P["chin_z"] - P["chin_t"], P["chin_z"]
h0, h1 = P["w_hole_z"] - P["plug_hole_t"] / 2, P["w_hole_z"] + P["plug_hole_t"] / 2
sr, tr = P["soft_r"], 3 * P["fillet_r"]
g = P["cable_g"]

def post_section(bp, hole_cut):
    bw = P["base_w"] / 2; ch = P["base_chamfer"]
    # base (section through X = -55 sits on the straight part of the pill)
    bp.poly([(yf - sr, bt)] + [(-bw + sr, bt)] + arc_pts((-bw + sr, bt - sr), sr, 90, 180, 6)[1:] + [(-bw, ch), (-bw + ch, 0), (bw - ch, 0), (bw, ch)]
            + arc_pts((bw - sr, bt - sr), sr, 0, 90, 6) + [(yb + sr, bt)])
    # post front with blend
    front = arc_pts((yf - sr, bt + sr), sr, -90, 0, 6) + [(yf, c0), (face - P["chin_d"], c0), (face - P["chin_d"], c1), (yf, c1), (yf, h0)]
    back_low = [(yb, h0)] + list(reversed(arc_pts((yb + sr, bt + sr), sr, 180, 270, 6)))
    if hole_cut:
        bp.poly(front + [(floor, h0), (yb, h0)] + back_low)
        top = [(floor, h1), (floor, zw + pr), (yf, zw + pr), (yf, zt - tr)] + arc_pts((yf + tr, zt - tr), tr, 180, 90, 6) + arc_pts((yb - tr, zt - tr), tr, 90, 0, 6) + [(yb, h1), (floor, h1)]
        bp.poly(top)
    else:
        bp.poly(front + [(floor, h0), (floor, zw + pr), (yf, zw + pr), (yf, zt - tr)] + arc_pts((yf + tr, zt - tr), tr, 180, 90, 6)
                + arc_pts((yb - tr, zt - tr), tr, 90, 0, 6) + [(yb, h0)] + back_low)

pages = []

# ================= 14.1 plane
pages.append(shell("14.1", "Make the plane through the post", "Step 14 · Watch cable path",
    banner("3D VIEW") + img3d(v3d(13, None, "hero", 4.2, (-30, 0, 45), plane_overlay), 40, 190, 980, 540)
    + dialog(240, 740, "OFFSET PLANE", [("Plane", "YZ  (Origin > YZ)", False), ("Distance", "watch_x   (-55.00 mm)", True)], 600),
    ["SOLID tab > CONSTRUCT > Offset Plane",
     "Click the YZ plane: in the browser open Origin and click YZ (the plane that runs front to back)",
     "In Distance type watch_x and press Tab. It shows -55.00 mm",
     "Look at the orange preview: it must slice the WATCH POST in half (left side). If it is on the AirPods side, type pods_x instead",
     "Click OK",
     "Browser > Construction > slow double-click Plane1 > type Watch section > Enter"],
    check="The plane cuts through the middle of the watch post, like the orange sheet in the picture."))

# ================= 14.2 hole sketch
bp = BP(80, 200, 930, 820, -45, 30, 15, 82, "Y (mm)   FRONT  ←   → BACK", "Z (mm) height above the table", 5)
bp.grid(); post_section(bp, False)
L = P["post_d"] + 2
R = [(floor, h0), (floor + L, h0), (floor + L, h1), (floor, h1)]
bp.new(R)
bp.poly([(floor - 3, P["w_hole_z"]), (floor + L + 3, P["w_hole_z"])], "#1F5FBF", "none", 1.6, dash="10 5")
bp.corner(R[0], f"({f2(floor)}, {f2(h0)})", -12, 28, "end")
bp.corner(R[1], f"({f2(floor + L)}, {f2(h0)})", 12, 28)
bp.corner(R[2], f"({f2(floor + L)}, {f2(h1)})", 12, -12)
bp.corner(R[3], f"({f2(floor)}, {f2(h1)})", -12, -12, "end")
bp.dim(R[3], R[2], 40, f"post_d + 2 = {f2(L)}")
bp.dim(R[0], R[3], 150, f"plug_hole_t = {f2(P['plug_hole_t'])}")
bp.dim((floor + L + 12, 0 + 15.5), (floor + L + 12, P["w_hole_z"]), 0, f"w_hole_z = {f2(P['w_hole_z'])}")
bp.label((floor + L + 12, 16.5), "(from Z 0)", MUTED, 12)
bp.pin(1, R[0], "first corner ON the pocket floor line", -150, 120)
bp.pin(2, R[2], "2nd corner past the post back", -40, -110)
bp.pin(3, ((floor + floor + L) / 2, P["w_hole_z"]), "construction line: midpoint to midpoint", 60, 150)
bp.label((-40, 80), "purple = Intersect outline (Fusion draws it)   orange = you draw   blue = dimensions", MUTED, 14, "start", "400")
pages.append(shell("14.2", "Sketch the hole (to scale)", "Step 14 · Watch cable path",
    banner("SKETCH ON: Watch section   VIEW: RIGHT") + bp.svg(),
    ["Create Sketch > browser Construction > Watch section",
     "ViewCube: RIGHT. Front of the dock is on the LEFT",
     "CREATE > Project / Include > Intersect > click the Dock body > OK (purple outline appears)",
     "Rectangle > 2-Point Rectangle: pin 1 on the pocket floor line, pin 2 past the post back. Esc",
     "Coincident: rectangle LEFT edge + the pocket floor line",
     "D: short edge > type plug_hole_t",
     "D: long edge > type post_d + 2",
     "Line from midpoint of left edge to midpoint of right edge (pin 3), Esc, select it, press X",
     "D: origin > that line, place it vertically > type w_hole_z",
     "FINISH SKETCH. Rename: Watch hole"],
    check="All black. Corners match the labels: bottom edge at Z 46.10, top at 52.90, left on Y -24.25, right at Y 13.25."))

# ================= 14.3 cut hole
pages.append(shell("14.3", "Cut the hole", "Step 14 · Watch cable path",
    banner("3D VIEW FROM BEHIND (after OK)") + img3d(v3d(14, "whole", "rear34", 6.0, (WX, 0, 50)), 40, 190, 980, 470)
    + dialog(220, 680, "EXTRUDE", [("Profiles", "the rectangle pieces (Shift-click)", False), ("Direction", "Symmetric", False),
                                     ("Measurement", "Whole Length", False), ("Distance", f"plug_hole_w   ({f2(P['plug_hole_w'])} mm)", True), ("Operation", "Cut", False)], 640),
    ["Press E (Extrude)",
     "Click inside the rectangle. The post outline splits it into pieces: Shift-click EVERY piece inside the rectangle",
     "Direction: Symmetric",
     "Measurement: Whole Length",
     "Distance: type plug_hole_w, press Tab (shows 12.65)",
     "Operation: Cut",
     "Click OK"],
    check="ViewCube BACK: a 12.65 wide x 6.80 tall hole comes out of the back of the post (orange in the picture)."))

# ================= 14.4 groove sketch
bp = BP(80, 200, 930, 820, -40, 22, 15, 62, "Y (mm)   FRONT  ←   → BACK", "Z (mm) height above the table", 5)
bp.grid(); post_section(bp, True)
Gr = [(yb - g, bt), (yb + 1, bt), (yb + 1, h0), (yb - g, h0)]
bp.new(Gr)
bp.corner(Gr[0], f"({f2(yb - g)}, {f2(bt)})", -12, 30, "end")
bp.corner(Gr[1], f"({f2(yb + 1)}, {f2(bt)})", 12, 30)
bp.corner(Gr[2], f"({f2(yb + 1)}, {f2(h0)})", 12, -14)
bp.corner(Gr[3], f"({f2(yb - g)}, {f2(h0)})", -12, -14, "end")
bp.dim((yb - g, 30), (yb, 30), -30, f"cable_g = {f2(g)}")
bp.dim(Gr[3], Gr[2], 50, f"cable_g + 1 = {f2(g + 1)}")
bp.label((yb + 1.5, 57), "post back line  Y = 2.75", PURPLE, 14, "start")
bp.poly([(yb, 56), (yb, 53.5)], PURPLE, "none", 1.5)
bp.label((-38, h0 + 1.2), "hole bottom wall  Z = 46.10", PURPLE, 14, "start")
bp.label((8, bt + 1.2), "base top  Z = 22.00", PURPLE, 14, "start")
bp.pin(1, Gr[2], "1st corner: right of post back, at hole bottom", -40, -150)
bp.pin(2, Gr[0], "2nd corner: inside the post, at base top", -80, 80)
bp.pin(3, ((Gr[0][0] + Gr[1][0]) / 2, bt), "bottom edge Collinear with base top", 60, 70)
bp.pin(4, ((Gr[2][0] + Gr[3][0]) / 2, h0), "top edge Collinear with hole bottom", 60, -90)
pages.append(shell("14.4", "Sketch the groove (to scale)", "Step 14 · Watch cable path",
    banner("SKETCH ON: Watch section   VIEW: RIGHT") + bp.svg(),
    ["Create Sketch > Construction > Watch section. ViewCube RIGHT",
     "Project / Include > Intersect > Dock body > OK. The hole shows as a GAP (two short purple lines at Z 46.1 and 52.9)",
     "2-Point Rectangle: pin 1 just RIGHT of the post back line at the hole bottom, pin 2 inside the post at the base top. Esc",
     "Collinear: rectangle bottom edge + base top line (pin 3)",
     "Collinear: rectangle top edge + hole bottom wall (pin 4)",
     "D: rectangle LEFT edge > post back line, place horizontally > type cable_g",
     "D: rectangle TOP edge > type cable_g + 1",
     "FINISH SKETCH. Rename: Watch groove"],
    check="All black. Corners: (-2.35, 22), (3.75, 22), (3.75, 46.10), (-2.35, 46.10). If Collinear fails, use Coincident on the corner points."))

# ================= 14.5 cut groove
pages.append(shell("14.5", "Cut the groove", "Step 14 · Watch cable path",
    banner("3D VIEW FROM BEHIND (after OK)") + img3d(v3d(14, "wgroove", "rear34", 6.0, (WX, 0, 45)), 40, 190, 980, 470)
    + dialog(220, 680, "EXTRUDE", [("Profiles", "all pieces inside the rectangle", False), ("Direction", "Symmetric", False),
                                     ("Measurement", "Whole Length", False), ("Distance", f"cable_g   ({f2(g)} mm)", True), ("Operation", "Cut", False)], 640),
    ["Press E",
     "Shift-click EVERY piece inside the groove rectangle (the post back line and the small R3 curve split it into 2 or 3)",
     "Direction: Symmetric. Measurement: Whole Length",
     "Distance: type cable_g, Tab (shows 5.10)",
     "Operation: Cut. OK",
     "Ctrl+S: Step 14 watch cable"],
    check="ViewCube BACK: a T shape. The hole across the top, a 5.10 wide slot from it straight down to the base."))

# ================= 15 MagSafe (stem section YZ at X = 0)
up = (math.sin(T), math.cos(T)); nf = (-math.cos(T), math.sin(T))
Bp = (P["pad_y"], P["pad_z"])
def yz(base, *terms):
    y, z = base
    for k, v in terms: y += k * v[0]; z += k * v[1]
    return (y, z)
tc = P["stem_t"] / math.cos(T)
A = (P["stem_y"], bt); Dp = (P["stem_y"] + tc, bt); Bk = yz(Bp, (-P["stem_t"], nf))
pk = P["puck_pocket_d"] / 2
def stem_section(bp, hole_cut=False):
    bp.poly([(-20, bt), (A[0] - P["foot_blend_r"], bt)] + arc_pts((A[0] - P["foot_blend_r"], bt + P["foot_blend_r"]), P["foot_blend_r"], -90, -15, 6))
    bp.poly([A, yz(Bp, (-P["pad_d"] / 2, up))])
    bp.poly(list(reversed(arc_pts((Dp[0] + P["foot_blend_r"], bt + P["foot_blend_r"]), P["foot_blend_r"], 180 + 15, 270, 6))) + [(80, bt)])
    bp.poly([Dp, yz(Bk, (-P["hub_d"] / 2, up))])
    bp.poly([yz(Bp, (P["hub_d"] / 2, up)), yz(Bp, (P["hub_d"] / 2, up), (-P["hub_t"], nf)), yz(Bp, (-P["hub_d"] / 2, up), (-P["hub_t"], nf)), yz(Bk, (-P["hub_d"] / 2, up))])
    bp.poly([yz(Bp, (-P["pad_d"] / 2, up)), yz(Bp, (-P["pad_d"] / 2, up), (P["pad_t"], nf)), yz(Bp, (-pk, up), (P["pad_t"], nf)),
             yz(Bp, (-pk, up), (P["pad_skin"], nf)), yz(Bp, (pk, up), (P["pad_skin"], nf)), yz(Bp, (pk, up), (P["pad_t"], nf)),
             yz(Bp, (P["pad_d"] / 2, up), (P["pad_t"], nf)), yz(Bp, (P["pad_d"] / 2, up)), yz(Bp, (P["hub_d"] / 2, up))])
hA, hB = P["mag_hole_r"] - P["plug_hole_t"] / 2, P["mag_hole_r"] + P["plug_hole_t"] / 2
Lh = P["pad_skin"] + P["stem_t"] + 1
HQ = [yz(Bp, (-hA, up), (P["pad_skin"], nf)), yz(Bp, (-hA, up), (P["pad_skin"] - Lh, nf)), yz(Bp, (-hB, up), (P["pad_skin"] - Lh, nf)), yz(Bp, (-hB, up), (P["pad_skin"], nf))]
MID = yz(Bp, (P["pad_skin"], nf))

bp = BP(80, 200, 930, 820, 0, 70, 80, 165, "Y (mm)   FRONT  ←   → BACK", "Z (mm) height above the table", 5)
bp.grid(); stem_section(bp)
bp.new(HQ)
X, Y_ = bp.p(*MID); bp.o.append(f'<circle cx="{X:.1f}" cy="{Y_:.1f}" r="7" fill="{ACC_D}"/>')
bp.corner(MID, f"centre point ({f2(MID[0])}, {f2(MID[1])})", -14, -16, "end")
for i, (q, dx, dy, an) in enumerate([(HQ[0], -14, -12, "end"), (HQ[1], 14, -12, "start"), (HQ[2], 14, 26, "start"), (HQ[3], -14, 26, "end")]):
    bp.corner(q, f"({f2(q[0])}, {f2(q[1])})", dx, dy, an)
bp.dim(MID, HQ[0], 70, f"mag_hole_r - plug_hole_t/2 = {f2(hA)}")
bp.dim(MID, HQ[3], 150, f"mag_hole_r + plug_hole_t/2 = {f2(hB)}")
bp.dim(HQ[3], HQ[2], -40, f"pad_skin + stem_t + 1 = {f2(Lh)}")
bp.label((2, 161), "pocket floor line runs along the pad, 55.70 long, leaning 15°", PURPLE, 14, "start")
bp.pin(1, MID, "Point on the MIDPOINT of the pocket floor", -60, -120)
bp.pin(2, HQ[3], "front short line Collinear with pocket floor", -80, 110)
pages.append(shell("15.1", "Sketch the pad hole (to scale)", "Step 15 · MagSafe cable path",
    banner("SKETCH ON: YZ plane   VIEW: RIGHT") + bp.svg(),
    ["Create Sketch > browser Origin > YZ. ViewCube RIGHT",
     "Project / Include > Intersect > Dock body > OK",
     "Zoom to the pad. CREATE > Point on the MIDPOINT of the pocket floor line (pin 1)",
     "Line: draw the 4 sides of the orange box near the LOWER end of the pocket floor, going back (right) through pad and stem. Esc",
     "Collinear: front short line + pocket floor line (pin 2)",
     "Perpendicular: one long line + pocket floor line. Parallel: the 2 long lines",
     "D: point > upper long line > type mag_hole_r - plug_hole_t / 2",
     "D: point > lower long line > type mag_hole_r + plug_hole_t / 2",
     "D: one long line > type pad_skin + stem_t + 1",
     "FINISH SKETCH. Rename: MagSafe hole"],
    check="All black. Shows 21.05, 27.85, 16.00. Corner labels match. The lower line sits on the pocket rim."))
pages.append(shell("15.2", "Cut the pad hole", "Step 15 · MagSafe cable path",
    banner("3D VIEW FROM BEHIND (after OK)") + img3d(v3d(15, "mhole", "rear34", 4.4, (0, 30, 95)), 40, 190, 980, 470)
    + dialog(220, 680, "EXTRUDE", [("Profiles", "the orange box (all pieces)", False), ("Direction", "Symmetric", False),
                                     ("Measurement", "Whole Length", False), ("Distance", f"plug_hole_w   ({f2(P['plug_hole_w'])} mm)", True), ("Operation", "Cut", False)], 640),
    ["Press E", "Shift-click every piece of the box", "Direction: Symmetric. Measurement: Whole Length",
     "Distance: type plug_hole_w, Tab (12.65)", "Operation: Cut. OK"],
    check="FRONT: slot at the bottom of the puck pocket. BACK: it comes out of the stem below the hub."))

GQ = [Dp, yz(Bk, (-hA, up)), yz(yz(Bk, (-hA, up)), (P["cable_g"], nf)), (Dp[0] - P["cable_g"] / math.cos(T), bt)]
bp = BP(80, 200, 930, 820, -5, 65, 15, 130, "Y (mm)   FRONT  ←   → BACK", "Z (mm) height above the table", 5)
bp.grid(); stem_section(bp)
bp.poly(HQ, PURPLE, "#F7F6F3", 2.4, True)
bp.new(GQ)
for q, dx, dy, an in [(GQ[0], 14, 28, "start"), (GQ[1], 14, -12, "start"), (GQ[2], -14, -12, "end"), (GQ[3], -14, 28, "end")]:
    bp.corner(q, f"({f2(q[0])}, {f2(q[1])})", dx, dy, an)
bp.dim(GQ[1], GQ[2], 40, f"cable_g = {f2(P['cable_g'])}")
bp.pin(1, ((GQ[0][0] + GQ[1][0]) / 2, (GQ[0][1] + GQ[1][1]) / 2), "back line Collinear with stem back", 110, 20)
bp.pin(2, ((GQ[0][0] + GQ[3][0]) / 2, bt), "bottom ends ON base top", -60, 70)
bp.pin(3, ((GQ[1][0] + GQ[2][0]) / 2, (GQ[1][1] + GQ[2][1]) / 2), "top line ON hole upper wall", -120, -40)
bp.label((-3, 126), "stem back line leans 15°: front edge of the stem is the parallel line to its left", PURPLE, 14, "start")
pages.append(shell("15.3", "Sketch the stem groove (to scale)", "Step 15 · MagSafe cable path",
    banner("SKETCH ON: YZ plane   VIEW: RIGHT") + bp.svg(),
    ["Create Sketch > Origin > YZ. ViewCube RIGHT",
     "Intersect > Dock body > OK (the pad hole shows as a gap)",
     "Line: 4 sides of a thin strip on the BACK of the stem, from the hole down to the base. Esc",
     "Collinear: the strip's back long line + the purple stem back line (pin 1)",
     "Parallel: the 2 long lines. D between them > type cable_g",
     "Coincident: both bottom corners on the base top line (pin 2)",
     "Coincident: top line on the hole's upper wall line (pin 3)",
     "FINISH SKETCH. Rename: Stem groove"],
    check="All black. Strip 5.10 thick along the stem back, from base top up to the hole."))
pages.append(shell("15.4", "Cut the stem groove", "Step 15 · MagSafe cable path",
    banner("3D VIEW FROM BEHIND (after OK)") + img3d(v3d(15, "mgroove", "rear34", 4.0, (0, 30, 75)), 40, 190, 980, 470)
    + dialog(220, 680, "EXTRUDE", [("Profiles", "the strip (all pieces)", False), ("Direction", "Symmetric", False),
                                     ("Measurement", "Whole Length", False), ("Distance", f"cable_g   ({f2(P['cable_g'])} mm)", True), ("Operation", "Cut", False)], 640),
    ["Press E", "Shift-click every piece of the strip", "Symmetric, Whole Length", "Distance: type cable_g, Tab (5.10)",
     "Operation: Cut. OK", "Ctrl+S: Step 15 MagSafe cable"],
    check="BACK: a 5.10 slot from the pad hole down the stem to the base."))

# ================= Underside (plan, X Y), seen from below
bl, bwid, ch = P["base_l"], P["base_w"], P["base_chamfer"]
cw, cy = P["cable_w"], P["chan_y"]
def rect(cx, cyy, w, h): return [(cx - w / 2, cyy - h / 2), (cx + w / 2, cyy - h / 2), (cx + w / 2, cyy + h / 2), (cx - w / 2, cyy + h / 2)]
plate = rect(0, P["plate_y"], P["plate_l"] + 2 * P["clearance"], P["plate_w"] + 2 * P["clearance"])
bendR = [(PX - cw / 2, FY - P["plug_hole_t"] / 2), (PX + cw / 2, FY - P["plug_hole_t"] / 2), (PX + cw / 2, FY + P["bend_r"]), (PX - cw / 2, FY + P["bend_r"])]
wh = rect(WX, P["w_hole_y"], P["plug_hole_t"], P["plug_hole_w"]); sh = rect(0, P["s_hole_y"], P["plug_hole_t"], P["plug_hole_w"])
exitR = [(-P["exit_w"] / 2, cy - cw / 2), (P["exit_w"] / 2, cy - cw / 2), (P["exit_w"] / 2, cy - cw / 2 + 30), (-P["exit_w"] / 2, cy - cw / 2 + 30)]
def under_base(bp, done):
    bp.poly(D["pill_pts"](bl, bwid) + [D["pill_pts"](bl, bwid)[0]], "#8E8A84", "none", 2.2)
    bp.poly(D["pill_pts"](bl - 2 * ch, bwid - 2 * ch) + [D["pill_pts"](bl - 2 * ch, bwid - 2 * ch)[0]], "#8E8A84", "none", 1.2, dash="6 4")
    bp.grey(rect(PX, FY, P["plug_hole_w"], P["plug_hole_t"]))
    if "plate" in done: bp.grey(plate)
    if "bend" in done: bp.grey(bendR)
    if "holes" in done: bp.grey(wh); bp.grey(sh)
    if "chan" in done:
        for a, b in [((WX, P["w_hole_y"]), (WX, cy)), ((WX, cy), (PX, cy)), ((PX, cy), (PX, FY))]:
            bp.poly([a, b], "#B8B4AD", "none", cw * bp.s)
        bp.grey(exitR)
    bp.poly([(0, -bwid / 2 - 4), (0, bwid / 2 + 4)], "#1F5FBF", "none", 1.4, dash="12 4 3 4")
    bp.label((0, bwid / 2 + 6), "centre line (construction)", "#1F5FBF", 13)
    bp.label((WX, -bwid / 2 - 7), "WATCH side (X negative)", INK, 14)
    bp.label((PX, -bwid / 2 - 7), "AIRPODS side (X positive)", INK, 14)
    bp.label((-bl / 2 + 8, bwid / 2 - 4), "BACK (Y +)", MUTED, 14, "start")
    bp.label((-bl / 2 + 8, -bwid / 2 + 6), "FRONT (Y −)", MUTED, 14, "start")
def UBP(): 
    b = BP(80, 210, 930, 800, -bl / 2 - 6, bl / 2 + 6, -bwid / 2 - 12, bwid / 2 + 12, "X (mm). Drawn from the TOP. In Fusion's BOTTOM view this is flipped top-to-bottom: FRONT (and the AirPods plug slot) is at the TOP of your screen", "Y (mm)", 5)
    b.grid(); return b
SU = "Underside · every sketch on the flat BOTTOM face (ViewCube BOTTOM)"

bp = UBP(); under_base(bp, [])
bp.new(plate)
bp.corner(plate[0], f"({f2(plate[0][0])}, {f2(plate[0][1])})", -10, 26, "end"); bp.corner(plate[2], f"({f2(plate[2][0])}, {f2(plate[2][1])})", 10, -12)
bp.dim(plate[0], plate[1], -34, f"plate_l + 2*clearance = {f2(P['plate_l'] + 1)}")
bp.dim(plate[1], plate[2], -30, f"plate_w + 2*clearance = {f2(P['plate_w'] + 1)}")
bp.dim((0, 0), (0, P["plate_y"]), -120, f"-plate_y = {f2(-P['plate_y'])}")
bp.pin(1, (0, P["plate_y"]), "rectangle centre ON the centre line", 160, 40)
pages.append(shell("16", "Steel plate pocket (to scale)", "Step 16 · " + SU,
    banner("SKETCH ON: base bottom face") + bp.svg()
    + dialog(1060, 760, "EXTRUDE", [("Distance", f"plate_t + clearance  ({f2(P['plate_t'] + P['clearance'])})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["ViewCube BOTTOM. Create Sketch > click the flat bottom face (inside the chamfer)",
     "Line from the origin toward the back, Esc, select, X, then Horizontal/Vertical: centre line",
     "Center Rectangle: centre on the centre line, in the FRONT half (pin 1)",
     "D: X edge > plate_l + 2 * clearance. D: Y edge > plate_w + 2 * clearance",
     "D: origin > rectangle centre (along Y) > -plate_y",
     "FINISH, rename Plate pocket. E > rectangle > fill the box below > OK"],
    check="Pocket floor to the base top face = 9.500 (Inspect > Measure)."))

bp = UBP(); under_base(bp, ["plate"])
bp.new(bendR)
bp.corner(bendR[0], f"({f2(bendR[0][0])}, {f2(bendR[0][1])})", -10, 26, "end"); bp.corner(bendR[2], f"({f2(bendR[2][0])}, {f2(bendR[2][1])})", 10, -12)
bp.dim(bendR[3], bendR[2], 24, f"cable_w = {f2(cw)}")
bp.dim((PX + 14, 0), (PX + 14, bendR[0][1]), 0, f"-front_y + plug_hole_t/2 = {f2(-bendR[0][1])}")
bp.dim((PX - 14, 0), (PX - 14, bendR[2][1]), 0, f"-front_y - bend_r = {f2(-bendR[2][1])}")
bp.dim((0, -bwid / 2 + 4), (PX, -bwid / 2 + 4), 0, f"pods_x = {f2(PX)}")
bp.pin(1, (PX, (bendR[0][1] + bendR[2][1]) / 2), "thin rectangle under the plug shaft (grey)", -60, -150)
pages.append(shell("17", "Cable bend pocket (to scale)", "Step 17 · " + SU,
    banner("SKETCH ON: base bottom face") + bp.svg()
    + dialog(1060, 760, "EXTRUDE", [("Distance", f"relief_h   ({f2(P['relief_h'])})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["Create Sketch > base bottom face",
     "2-Point Rectangle under the AirPods plug shaft, thin, reaching toward the back (pin 1)",
     "Construction line down its middle (midpoint to midpoint, X)",
     "D: width > cable_w. D: origin > middle line (X) > pods_x",
     "D: origin > front edge (Y) > -front_y + plug_hole_t / 2",
     "D: origin > back edge (Y) > -front_y - bend_r",
     "FINISH, rename Bend pocket. E > rectangle > box below > OK"],
    check="Corners as labelled. Pocket 16.10 deep: the cable can bend under the plug."))

bp = UBP(); under_base(bp, ["plate", "bend"])
bp.new(wh); bp.new(sh)
for q, dx, dy, an in [(wh[0], -10, 26, "end"), (wh[2], 10, -12, "start"), (sh[0], -10, 26, "end"), (sh[2], 10, -12, "start")]:
    bp.corner(q, f"({f2(q[0])}, {f2(q[1])})", dx, dy, an)
bp.dim(wh[0], wh[1], -26, f"plug_hole_t = {f2(P['plug_hole_t'])}")
bp.dim(sh[1], sh[2], -26, f"plug_hole_w = {f2(P['plug_hole_w'])}")
bp.dim((WX - 14, 0), (WX - 14, P["w_hole_y"]), 0, f"w_hole_y = {f2(P['w_hole_y'])}")
bp.dim((22, 0), (22, P["s_hole_y"]), 0, f"s_hole_y = {f2(P['s_hole_y'])}")
bp.dim((0, -bwid / 2 + 4), (WX, -bwid / 2 + 4), 0, f"pods_x = {f2(PX)}")
pages.append(shell("18", "Cable drop holes (to scale)", "Step 18 · " + SU,
    banner("SKETCH ON: base bottom face") + bp.svg()
    + dialog(1060, 760, "EXTRUDE", [("Extent", "All", False), ("Operation", "Cut (going UP)", False)], 510),
    ["Create Sketch > base bottom face, draw the centre line",
     "Center Rectangle behind the watch post (watch side)",
     "Center Rectangle on the centre line behind the stem; Coincident its centre to the centre line",
     "D both: X edge > plug_hole_t, Y edge > plug_hole_w",
     "D watch hole centre: X > pods_x, Y > w_hole_y",
     "D MagSafe hole centre: Y > s_hole_y",
     "FINISH, rename Drop holes. E > both > Extent All > Cut > OK"],
    check="From TOP: one hole right behind the post groove, one behind the stem foot. A USB-C plug fits through each."))

bp = UBP(); under_base(bp, ["plate", "bend", "holes"])
for a, b in [((WX, P["w_hole_y"]), (WX, cy)), ((WX, cy), (PX, cy)), ((PX, cy), (PX, FY))]:
    bp.poly([a, b], "#FFD7A3", "none", cw * bp.s); bp.poly([a, b], ACC_D, "none", 1.4, dash="8 4")
bp.new(exitR)
bp.label(((WX + 0) / 2, cy + 5), "slot B", ACC_D, 14); bp.label((WX - 6, (P["w_hole_y"] + cy) / 2), "slot A", ACC_D, 14, "end"); bp.label((PX + 6, 5), "slot C", ACC_D, 14, "start")
bp.dim((WX + 8, 0), (WX + 8, cy), 0, f"chan_y = {f2(cy)}")
bp.dim((-P["exit_w"] / 2, bwid / 2 + 6), (P["exit_w"] / 2, bwid / 2 + 6), 0, f"exit_w = {f2(P['exit_w'])}")
bp.dim((PX + 10, 0), (PX + 10, FY), 0, f"-front_y = {f2(-FY)}")
bp.dim((30, cy - cw / 2), (30, cy + cw / 2), 0, f"cable_w = {f2(cw)}")
bp.corner(exitR[0], f"({f2(exitR[0][0])}, {f2(exitR[0][1])})", -10, 24, "end")
pages.append(shell("19", "Channels and back exit (to scale)", "Step 19 · " + SU,
    banner("SKETCH ON: base bottom face") + bp.svg()
    + dialog(1060, 790, "EXTRUDE", [("Distance", f"cable_w   ({f2(cw)})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["Create Sketch > bottom face, draw the centre line",
     "Slot > Center to Center: A from the watch hole centre to the back; B across; C forward to the bend pocket (snap each start to the previous end)",
     "D each slot width > cable_w. Horizontal/Vertical on each centre line",
     "D positions: A and C lines > pods_x; B line > chan_y; A start > w_hole_y; C end > -front_y",
     "2-Point Rectangle (exit) across the centre line, past the back edge. Symmetry about the centre line. D width > exit_w, front edge > chan_y - cable_w / 2, length 30",
     "FINISH, rename Channels. E > all regions > Cut > OK"],
    check="BACK view: one 15.80 x 5.60 opening at the bottom centre. Nothing touches the plate pocket."))

bp = UBP(); under_base(bp, ["plate", "bend", "holes", "chan"])
feet = [(sx * P["foot_x"], sy * P["foot_y"]) for sx in (-1, 1) for sy in (-1, 1)]
for fx, fy in feet:
    bp.poly(D["circle_pts"](fx, fy, P["foot_d"] / 2) + [D["circle_pts"](fx, fy, P["foot_d"] / 2)[0]], ACC_D, "#FFD7A3", 3)
    bp.corner((fx, fy), f"({f2(fx)}, {f2(fy)})", 12 if fx > 0 else -12, -12, "start" if fx > 0 else "end")
bp.poly([(-bl / 2 - 4, 0), (bl / 2 + 4, 0)], "#1F5FBF", "none", 1.4, dash="12 4 3 4")
bp.dim((0, -bwid / 2 + 2), (P["foot_x"], -bwid / 2 + 2), 0, f"foot_x = {f2(P['foot_x'])}")
bp.dim((P["foot_x"] + 12, 0), (P["foot_x"] + 12, P["foot_y"]), 0, f"foot_y = {f2(P['foot_y'])}")
bp.pin(1, (P["foot_x"], P["foot_y"]), "draw this one, Ø foot_d = 10.00, then Mirror twice", -200, -40)
pages.append(shell("20", "Foot pockets (to scale)", "Step 20 · " + SU,
    banner("SKETCH ON: base bottom face") + bp.svg()
    + dialog(1060, 760, "EXTRUDE", [("Distance", f"foot_pocket   ({f2(P['foot_pocket'])})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["Create Sketch > bottom face. Centre line along Y + construction line along X through the origin",
     "Center Diameter Circle near one corner (pin 1)",
     "D: circle > foot_d. D: origin > centre along X > foot_x, along Y > foot_y",
     "Mirror the circle about the Y line, then both about the X line: 4 circles",
     "FINISH, rename Feet. E > 4 circles > Cut > OK. Set Dock opacity back to 100%. Ctrl+S"],
    check="4 pockets at (±80, ±30), 10 across, 2 deep, none touching a channel."))

bp = UBP(); under_base(bp, ["plate", "bend", "holes", "chan"])
pl = rect(0, P["plate_y"], P["plate_l"], P["plate_w"])
bp.new(pl)
bp.dim(pl[0], pl[1], -30, f"plate_l = {f2(P['plate_l'])}")
bp.dim(pl[1], pl[2], -30, f"plate_w = {f2(P['plate_w'])}")
bp.dim(plate[3], pl[3], 0, f"clearance = {f2(P['clearance'])}")
bp.corner(pl[0], f"({f2(pl[0][0])}, {f2(pl[0][1])})", -10, 26, "end")
pages.append(shell("21", "Steel plate body (to scale)", "Step 21 · Finish",
    banner("SKETCH ON: floor of the plate pocket") + bp.svg()
    + dialog(1060, 760, "EXTRUDE", [("Distance", f"plate_t   ({f2(P['plate_t'])}), DOWN", True), ("Operation", "New Body", False)], 510),
    ["ViewCube BOTTOM. Create Sketch > the floor INSIDE the plate pocket",
     "Project / Include > Project > the 4 pocket floor edges",
     "Center Rectangle inside. D: X edge > plate_l, Y edge > plate_w",
     "D: rectangle left edge > projected left edge > clearance; front edge > projected front edge > clearance",
     "FINISH, rename Plate. E > inner rectangle > box below > OK. Rename body: Steel plate",
     "Right-click Dock > Physical Material: PLA. Steel plate: Steel"],
    check="Steel plate: 70 x 34 x 12, volume 28,560 mm3, about 224 g."))

for i, pg in enumerate(pages):
    open(os.path.join(OUT, f"b3_{i:02d}.svg"), "w").write(pg)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>']
html += pages; html.append("</body></html>")
open(os.path.join(OUT, "booklet3.html"), "w").write("".join(html))
print("pages", len(pages))
