"""Clearer Lego-style booklet, steps 14 to 23 (original design, 100 parameters).
Each step is split into small pages: one picture, numbered actions, parameter chips, a check.
Run: python3 make_booklet2.py <out_dir>
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "make_booklet.py")
src = open(path).read(); src = src[:src.index("# ---------- pages ----------")]
src = src.replace('''        col = ACC_HEX if hi == "wcable" else "#3A3A3E"
        v.poly([(WX - hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz + ht/2), (WX - hw/2, yb, hz + ht/2)], col)
        v.poly([(WX - g/2, yb, bt), (WX + g/2, yb, bt), (WX + g/2, yb, hz - ht/2), (WX - g/2, yb, hz - ht/2)], col)''',
'''        col = ACC_HEX if hi in ("wcable", "whole") else "#3A3A3E"
        v.poly([(WX - hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz + ht/2), (WX - hw/2, yb, hz + ht/2)], col)
        col = ACC_HEX if hi in ("wcable", "wgroove") else "#3A3A3E"
        if hi != "whole":
            v.poly([(WX - g/2, yb, bt), (WX + g/2, yb, bt), (WX + g/2, yb, hz - ht/2), (WX - g/2, yb, hz - ht/2)], col)''')
src = src.replace('''        col = ACC_HEX if hi == "mcable" else "#3A3A3E"
        back = mul(n_f, -P0["stem_t"] - 0.3)
        hc = add(add(B, back), mul(up_t, -P0["mag_hole_r"]))
        v.poly(place(rrect(P0["plug_hole_w"], P0["plug_hole_t"], 0.5), hc, ex, up_t), col)''',
'''        col = ACC_HEX if hi in ("mcable", "mhole") else "#3A3A3E"
        back = mul(n_f, -P0["stem_t"] - 0.3)
        hc = add(add(B, back), mul(up_t, -P0["mag_hole_r"]))
        v.poly(place(rrect(P0["plug_hole_w"], P0["plug_hole_t"], 0.5), hc, ex, up_t), col)
        col = ACC_HEX if hi in ("mcable", "mgroove") else "#3A3A3E"
        if hi == "mhole": col = None''')
src = src.replace('''        v.poly([add(a0, (-g, 0, 0)), add(a0, (g, 0, 0)), add(a1, (g, 0, 0)), add(a1, (-g, 0, 0))], col)''',
'''        if col: v.poly([add(a0, (-g, 0, 0)), add(a0, (g, 0, 0)), add(a1, (g, 0, 0)), add(a1, (-g, 0, 0))], col)''')
OUT = sys.argv[1]; sys.argv = [path, OUT]
ns = {"__file__": path, "__name__": "x"}; exec(compile(src, path, "exec"), ns)
G, P, mv, inner, D = ns["G"], ns["P0"], ns["make_view"], ns["inner"], ns["D"]
add, mul, place, circle, rrect, dot = ns["add"], ns["mul"], ns["place"], ns["circle"], ns["rrect"], G["dot"]
ex, up_t, n_f, B = ns["ex"], ns["up_t"], ns["n_f"], ns["B"]
WX, PX, FY, bt = ns["WX"], ns["PX"], ns["FY"], ns["bt"]
model, under, esc = ns["model"], ns["under"], ns["esc"]
T = math.radians(P["pad_tilt"])
W, H = 1600, 1131
ACC, ACC_D, INK, MUTED, PURPLE = "#F28C18", "#B35F00", "#1B1B1E", "#6B6862", "#8E5CC9"

def v3d(upto, hi, cam, k, center, extra=None):
    v = mv(cam, k, center, 980, 900); model(v, upto, hi)
    if extra: extra(v)
    return ("3d", v.W, v.H, inner(v.svg(v.W, v.H)).replace("{{clock}}", "#FF8A3D"))

# ---------- section pictures (what the sketch looks like after Project/Include > Intersect) ----------
class Sec:
    def __init__(self, w, h, ox, oy, s):
        h = h + 12; w = w + 80; ox = ox + 40
        self.I = ns["Inset"](w, h); self.v = self.I.view(ox, oy, s); self.w, self.h = w, h
    def outline(self, pts, closed=True):
        self.v.path(pts, closed, 0.55, None, "none")
        self.I.sh.o[-1] = self.I.sh.o[-1].replace('stroke="#111"', f'stroke="{PURPLE}"')
    def new(self, pts):
        self.v.path(pts, True, 0.55, None, "#FFD7A3")
        self.I.sh.o[-1] = self.I.sh.o[-1].replace('stroke="#111"', f'stroke="{ACC_D}"')
    def text(self, x, y, s, size=3.2, col=MUTED, anchor="start", weight="normal"):
        X, Y = self.v.p(x, y)
        self.I.sh.add(f'<text x="{X:.2f}" y="{Y:.2f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{weight}" font-family="Arial">{s}</text>')
    def svg(self):
        b, w, h = self.I.svg()
        b = b.replace('font-size="5.2"', 'font-size="3.3"').replace('font-size="5.5"', 'font-size="3.6"')
        return ("2d", w, h, b)

def post_outline(sec, with_hole=False):
    r = P["post_d"]/2; yf, yb = FY - r, FY + r
    face, floor = P["watch_face_y"], P["watch_face_y"] + P["watch_t"]
    zt, zw, pr = P["post_h"], P["watch_z"], P["watch_pocket_d"]/2
    c0, c1 = P["chin_z"] - P["chin_t"], P["chin_z"]
    h0, h1 = P["w_hole_z"] - P["plug_hole_t"]/2, P["w_hole_z"] + P["plug_hole_t"]/2
    sec.outline([(yf - 25, bt), (yb + 25, bt)], closed=False)
    sec.outline([(yf - 25, 0), (yb + 25, 0)], closed=False)
    front = [(yf, bt), (yf, c0), (face - P["chin_d"], c0), (face - P["chin_d"], c1), (yf, c1), (yf, zw - pr), (floor, zw - pr)]
    if with_hole:
        front += [(floor, h0), (yb, h0)]
        sec.outline(D["round_poly"](front + [(yb, bt)], 0) if False else front + [(yb, h0), (yb, bt)], closed=False)
        top = [(yb, h1), (floor, h1), (floor, zw + pr), (yf, zw + pr), (yf, zt), (yb, zt)]
        sec.outline(D["round_poly"](top, [0, 0, 0, 0, 3*P["fillet_r"], 3*P["fillet_r"]]), closed=True)
    else:
        pts = front + [(floor, zw + pr), (yf, zw + pr), (yf, zt), (yb, zt), (yb, bt)]
        sec.outline(D["round_poly"](pts, [0]*9 + [3*P["fillet_r"], 3*P["fillet_r"], 0]), closed=False)
    return yf, yb, face, floor, h0, h1

def sec_watch_hole():
    s = Sec(120, 95, 70, 88, 1.0)
    yf, yb, face, floor, h0, h1 = post_outline(s)
    L = P["post_d"] + 2
    s.new([(floor, h0), (floor + L, h0), (floor + L, h1), (floor, h1)])
    s.v.cl((floor - 3, P["w_hole_z"]), (floor + L + 3, P["w_hole_z"]))
    s.v.dim((floor, h1), (floor + L, h1), 5, "post_d + 2", True)
    s.v.dim((floor + L, h0), (floor + L, h1), 6, "plug_hole_t", False)
    s.v.dim((floor + L, 0), (floor + L, P["w_hole_z"]), 20, "w_hole_z", False)
    s.v.leader((floor, h0 - 1), (-10, 22), "left edge ON pocket floor", "end")
    s.text(yf - 22, 86, "FRONT", 3.6, INK, weight="bold"); s.text(yb + 22, 86, "BACK", 3.6, INK, "end", "bold")
    s.text(yf - 22, -5, "purple = Intersect outline (already there),  orange = what you draw", 3.0)
    return s.svg()

def sec_watch_groove():
    s = Sec(120, 95, 70, 88, 1.0)
    yf, yb, face, floor, h0, h1 = post_outline(s, with_hole=True)
    g = P["cable_g"]
    s.new([(yb - g, bt), (yb + 1, bt), (yb + 1, h0), (yb - g, h0)])
    s.v.dim((yb - g, bt + 3), (yb, bt + 3), 0, "", True)
    s.v.leader((yb - g/2, bt + 10), (16, -2), "cable_g  (5.1 into the post)")
    s.v.leader((yb + 1, bt + 4), (16, 10), "+1 sticks out behind")
    s.v.leader((yb - g/2, h0), (16, -10), "top edge ON hole bottom")
    s.v.leader((yb - g/2, bt), (-24, 8), "bottom edge ON base top", "end")
    s.text(yf - 22, 86, "FRONT", 3.6, INK, weight="bold"); s.text(yb + 22, 86, "BACK", 3.6, INK, "end", "bold")
    s.text(yf - 22, -5, "purple = Intersect outline (already there),  orange = what you draw", 3.0)
    return s.svg()

def yz(base, *terms):
    y, z = base
    for k, v in terms: y += k * v[0]; z += k * v[1]
    return (y, z)
upv, nfv = (math.sin(T), math.cos(T)), (-math.cos(T), math.sin(T))
Bp = (P["pad_y"], P["pad_z"])

def stem_outline(s):
    tc = P["stem_t"] / math.cos(T)
    A = (P["stem_y"], bt); Dp = (P["stem_y"] + tc, bt); Bk = yz(Bp, (-P["stem_t"], nfv))
    s.outline([(-10, bt), (75, bt)], closed=False)
    s.outline([A, yz(Bp, (-P["pad_d"]/2, upv))], closed=False)
    s.outline([Dp, yz(Bk, (-P["hub_d"]/2, upv))], closed=False)
    hub = [yz(Bp, (P["hub_d"]/2, upv)), yz(Bp, (P["hub_d"]/2, upv), (-P["hub_t"], nfv)), yz(Bp, (-P["hub_d"]/2, upv), (-P["hub_t"], nfv)), yz(Bp, (-P["hub_d"]/2, upv))]
    s.outline(hub, closed=False)
    pk = P["puck_pocket_d"]/2
    pad = [yz(Bp, (-P["pad_d"]/2, upv)), yz(Bp, (-P["pad_d"]/2, upv), (P["pad_t"], nfv)), yz(Bp, (-pk, upv), (P["pad_t"], nfv)),
           yz(Bp, (-pk, upv), (P["pad_skin"], nfv)), yz(Bp, (pk, upv), (P["pad_skin"], nfv)), yz(Bp, (pk, upv), (P["pad_t"], nfv)),
           yz(Bp, (P["pad_d"]/2, upv), (P["pad_t"], nfv)), yz(Bp, (P["pad_d"]/2, upv))]
    s.outline(pad, closed=True)
    return A, Dp, Bk

def sec_mag_hole():
    s = Sec(120, 110, 40, 100, 0.62)
    A, Dp, Bk = stem_outline(s)
    h0, h1 = P["mag_hole_r"] - P["plug_hole_t"]/2, P["mag_hole_r"] + P["plug_hole_t"]/2
    L = P["pad_skin"] + P["stem_t"] + 1
    q = [yz(Bp, (-h0, upv), (P["pad_skin"], nfv)), yz(Bp, (-h0, upv), (P["pad_skin"] - L, nfv)),
         yz(Bp, (-h1, upv), (P["pad_skin"] - L, nfv)), yz(Bp, (-h1, upv), (P["pad_skin"], nfv))]
    s.new(q)
    mid = yz(Bp, (P["pad_skin"], nfv))
    X, Y = s.v.p(*mid); s.I.sh.add(f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="1.2" fill="{ACC_D}"/>')
    s.v.leader(mid, (-18, -10), "point: midpoint of pocket floor", "end")
    s.v.leader(q[0], (-26, 4), "upper long line: mag_hole_r - plug_hole_t/2", "end")
    s.v.leader(q[3], (-26, 12), "lower long line: mag_hole_r + plug_hole_t/2", "end")
    s.v.leader(q[1], (16, 4), "length: pad_skin + stem_t + 1")
    s.text(-8, 108, "FRONT", 3.6, INK, weight="bold"); s.text(78, 108, "BACK", 3.6, INK, "end", "bold"); s.text(-8, 4, "purple = Intersect outline,  orange = what you draw", 3.0)
    return s.svg()

def sec_stem_groove():
    s = Sec(120, 110, 40, 100, 0.62)
    A, Dp, Bk = stem_outline(s)
    h0 = P["mag_hole_r"] - P["plug_hole_t"]/2
    q = [Dp, yz(Bk, (-h0, upv)), yz(Bk, (-h0, upv), (P["cable_g"], nfv)), yz(Dp, (P["cable_g"] / math.cos(T), (-1, 0)))]
    q = [Dp, yz(Bk, (-h0, upv)), yz(yz(Bk, (-h0, upv)), (P["cable_g"], nfv)), (Dp[0] - P["cable_g"] / math.cos(T), bt)]
    s.new(q)
    s.v.leader(((q[0][0] + q[1][0])/2, (q[0][1] + q[1][1])/2), (18, 0), "back line ON stem back (Collinear)")
    s.v.leader(((q[2][0] + q[3][0])/2, (q[2][1] + q[3][1])/2), (-20, -8), "parallel, cable_g inside", "end")
    s.v.leader(q[1], (16, -6), "top: ON hole's upper wall")
    s.v.leader(q[3], (-18, 8), "bottom: ON base top", "end")
    s.text(-8, 108, "FRONT", 3.6, INK, weight="bold"); s.text(78, 108, "BACK", 3.6, INK, "end", "bold"); s.text(-8, 4, "purple = Intersect outline,  orange = what you draw", 3.0)
    return s.svg()

# ---------- 3D extras ----------
def plane_overlay(v):
    x = WX
    pts = [(x, -55, -2), (x, 55, -2), (x, 55, 95), (x, -55, 95)]
    v.poly(pts, "#F28C18", "#B35F00", 2, op=0.28)

def plane_overlay_xz(v):
    y = P["watch_face_y"]
    v.poly([(-110, y, -2), (110, y, -2), (110, y, 100), (-110, y, 100)], "#F28C18", "#B35F00", 2, op=0.22)

# ---------- page ----------
def chip_w(t): return 18 + 11.7 * len(t)
def page(code, title, stage, image, steps, check=None, note=None, view_label=None):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="0" y="0" width="{W}" height="12" fill="{ACC}"/>',
         f'<rect x="34" y="40" width="{max(120, 40 + 34*len(code))}" height="110" rx="22" fill="{INK}"/>',
         f'<text x="{34 + max(120, 40 + 34*len(code))/2}" y="118" font-size="{64 if len(code) < 4 else 52}" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{code}</text>',
         f'<text x="{60 + max(120, 40 + 34*len(code))}" y="92" font-size="40" font-weight="700" fill="{INK}" font-family="Arial">{esc(title)}</text>',
         f'<text x="{62 + max(120, 40 + 34*len(code))}" y="130" font-size="21" fill="{MUTED}" font-family="Arial">{esc(stage)}</text>']
    kind, vw, vh, body = image
    bg = "#F7F6F3" if kind == "2d" else "#FFFFFF"
    o.append(f'<rect x="30" y="170" width="930" height="920" rx="16" fill="{bg}" stroke="#E2DFDA" stroke-width="2"/>')
    if view_label:
        o.append(f'<rect x="50" y="186" width="{20 + 11*len(view_label)}" height="34" rx="8" fill="{INK}"/><text x="60" y="210" font-size="18" font-weight="700" fill="#fff" font-family="Arial">{esc(view_label)}</text>')
    o.append(f'<svg x="40" y="230" width="910" height="850" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid meet">{body}</svg>')
    x0, y = 990, 190
    for i, (text, chips) in enumerate(steps, 1):
        o.append(f'<circle cx="{x0 + 18}" cy="{y + 2}" r="17" fill="{ACC}"/><text x="{x0 + 18}" y="{y + 9}" font-size="19" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{i}</text>')
        # wrap text at ~38 chars
        words, lines, cur = text.split(), [], ""
        for w_ in words:
            if len(cur) + len(w_) + 1 > 40: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        for j, ln in enumerate(lines):
            o.append(f'<text x="{x0 + 48}" y="{y + 9 + j * 26}" font-size="21" fill="{INK}" font-family="Arial">{esc(ln)}</text>')
        y += 26 * len(lines)
        cx = x0 + 48
        if chips:
            y += 6
            for c in chips:
                cw = chip_w(c)
                if cx + cw > W - 30: cx = x0 + 48; y += 42
                o.append(f'<rect x="{cx}" y="{y - 14}" width="{cw}" height="34" rx="8" fill="#FFF1DE" stroke="#F5C27A" stroke-width="2"/>')
                o.append(f'<text x="{cx + 8}" y="{y + 9}" font-size="19" font-weight="700" fill="{ACC_D}" font-family="Consolas, monospace">{esc(c)}</text>')
                cx += cw + 10
            y += 30
        y += 22
    if check:
        o.append(f'<rect x="{x0}" y="{1000}" width="{W - x0 - 30}" height="90" rx="12" fill="#E9F6EC" stroke="#8CC79A" stroke-width="2"/>')
        o.append(f'<text x="{x0 + 18}" y="{1032}" font-size="18" font-weight="700" fill="#1F6B33" font-family="Arial">CHECK</text>')
        words, lines, cur = check.split(), [], ""
        for w_ in words:
            if len(cur) + len(w_) + 1 > 48: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        for j, ln in enumerate(lines[:2]):
            o.append(f'<text x="{x0 + 18}" y="{1058 + j * 24}" font-size="19" fill="#1F6B33" font-family="Arial">{esc(ln)}</text>')
    if note:
        o.append(f'<text x="44" y="1116" font-size="17" fill="{MUTED}" font-family="Arial">{esc(note)}</text>')
    o.append(f'<text x="{W - 30}" y="{H - 12}" font-size="14" fill="{MUTED}" text-anchor="end" font-family="Arial">3-in-1 dock booklet · steps 14 to 23</text></svg>')
    return "".join(o)

pages = []
S14 = "Step 14 · Watch cable path (5 pages)"
pages.append(page("14.1", "Plane through the post", S14, v3d(13, None, "hero", 4.2, (-30, 0, 45), plane_overlay),
    [("SOLID > CONSTRUCT > Offset Plane", None),
     ("Click the YZ plane (browser: Origin > YZ). It runs front to back.", None),
     ("In Distance type", ["watch_x"]),
     ("Look at the orange preview: it must cut through the MIDDLE of the watch post. If it is on the AirPods side, type", ["pods_x"]),
     ("Click OK", None),
     ("Browser > Construction: rename the plane to Watch section", None)],
    check="Distance shows -55.00 and the plane slices the post in half (like the orange sheet).", view_label="3D VIEW"))
pages.append(page("14.2", "Sketch the hole", S14, sec_watch_hole(),
    [("Create Sketch > click the Watch section plane", None),
     ("ViewCube: click RIGHT (front of the dock is on the LEFT)", None),
     ("CREATE > Project / Include > Intersect > click the Dock body > OK. You now see the purple outline.", None),
     ("2-Point Rectangle: start on the pocket floor line, drag right past the back of the post", None),
     ("Coincident: rectangle left edge + pocket floor line", None),
     ("D: short edge, long edge", ["plug_hole_t", "post_d + 2"]),
     ("Line from midpoint to midpoint, press X. D: origin to that line (vertical)", ["w_hole_z"]),
     ("FINISH SKETCH, rename Watch hole", None)],
    check="All black. Bottom edge level with the pocket bottom (46.1). Shows 6.80, 37.50, 49.50.", view_label="SKETCH, VIEW: RIGHT"))
pages.append(page("14.3", "Cut the hole", S14, v3d(14, "whole", "rear34", 6.0, (WX, 0, 50)),
    [("Press E, click inside the rectangle (all pieces inside the post)", None),
     ("Direction: Symmetric", None), ("Measurement: Whole Length", None),
     ("Distance", ["plug_hole_w"]), ("Operation: Cut, then OK", None)],
    check="ViewCube BACK: a 12.65 x 6.8 hole comes out of the back of the post (orange).", view_label="3D VIEW FROM BEHIND"))
pages.append(page("14.4", "Sketch the groove", S14, sec_watch_groove(),
    [("Create Sketch > Watch section plane, ViewCube RIGHT", None),
     ("Intersect the Dock body again (the hole now shows as a gap)", None),
     ("2-Point Rectangle: from just behind the post back at the hole, down and into the post to the base top", None),
     ("Coincident: bottom edge + base top line", None),
     ("Coincident: top edge + bottom wall of the hole", None),
     ("D: inner edge to post back line", ["cable_g"]),
     ("D: top edge width", ["cable_g + 1"]),
     ("FINISH SKETCH, rename Watch groove", None)],
    check="All black. The orange strip runs from the hole down to the base, 5.1 into the post.", view_label="SKETCH, VIEW: RIGHT"))
pages.append(page("14.5", "Cut the groove", S14, v3d(14, "wgroove", "rear34", 6.0, (WX, 0, 45)),
    [("Press E, click the strip", None), ("Symmetric, Whole Length", None), ("Distance", ["cable_g"]),
     ("Operation: Cut, then OK", None), ("Ctrl+S: Step 14 watch cable", None)],
    check="From BACK: one slot from the hole straight down to the base. The cable presses in from behind.",
    view_label="3D VIEW FROM BEHIND", note="Assembly later: puck in the pocket, cable out through the hole, pressed into the groove."))

S15 = "Step 15 · MagSafe cable path (4 pages)"
pages.append(page("15.1", "Sketch the pad hole", S15, sec_mag_hole(),
    [("Create Sketch > YZ plane (browser: Origin > YZ). ViewCube RIGHT", None),
     ("Project / Include > Intersect > Dock body > OK", None),
     ("CREATE > Point on the MIDPOINT of the pocket floor line (triangle snap)", None),
     ("Line: 4 lines as a thin box at the LOWER end of the pocket floor, going back through pad and stem", None),
     ("Collinear: front short line + pocket floor line. Perpendicular + Parallel for the long lines", None),
     ("D: point to upper line, point to lower line, long line", ["mag_hole_r - plug_hole_t / 2", "mag_hole_r + plug_hole_t / 2", "pad_skin + stem_t + 1"]),
     ("FINISH SKETCH, rename MagSafe hole", None)],
    check="All black. Shows 21.05, 27.85 and 16.00. The lower line sits on the pocket rim.", view_label="SKETCH, VIEW: RIGHT"))
pages.append(page("15.2", "Cut the pad hole", S15, v3d(15, "mhole", "rear34", 4.4, (0, 30, 95)),
    [("Press E, click the thin box", None), ("Symmetric, Whole Length", None), ("Distance", ["plug_hole_w"]),
     ("Operation: Cut, then OK", None)],
    check="FRONT: a slot at the bottom of the puck pocket. BACK: it comes out of the stem below the hub.", view_label="3D VIEW FROM BEHIND"))
pages.append(page("15.3", "Sketch the stem groove", S15, sec_stem_groove(),
    [("Create Sketch > YZ plane, ViewCube RIGHT", None),
     ("Intersect the Dock body", None),
     ("Line: thin 4-sided strip on the stem back, from the hole down to the base", None),
     ("Collinear: back long line + purple stem back line", None),
     ("Parallel: the two long lines. D between them", ["cable_g"]),
     ("Coincident: bottom line ends on base top; top line on the hole's upper wall", None),
     ("FINISH SKETCH, rename Stem groove", None)],
    check="All black. A 5.1 strip along the back of the stem.", view_label="SKETCH, VIEW: RIGHT"))
pages.append(page("15.4", "Cut the stem groove", S15, v3d(15, "mgroove", "rear34", 4.0, (0, 30, 75)),
    [("Press E, click the strip", None), ("Symmetric, Whole Length", None), ("Distance", ["cable_g"]),
     ("Operation: Cut, then OK", None), ("Ctrl+S: Step 15 MagSafe cable", None)],
    check="From BACK: a slot from the pad hole down the stem to the base. Stem keeps 6.9 in front of it.", view_label="3D VIEW FROM BEHIND"))

SU = "Underside · all sketches on the base BOTTOM face"
def U(hi):
    body, w, h = under(hi)
    return ("2d", w, h, body)
pages.append(page("16", "Steel plate pocket", "Step 16 · " + SU, U("plate"),
    [("ViewCube: BOTTOM", None), ("Create Sketch > click the flat bottom face (inside the chamfer)", None),
     ("Line from origin along Y, press X, Horizontal/Vertical (centre line)", None),
     ("Center Rectangle in the FRONT half, centre ON the centre line", None),
     ("D: two edges, origin to centre", ["plate_l + 2 * clearance", "plate_w + 2 * clearance", "-plate_y"]),
     ("FINISH SKETCH, rename Plate pocket", None),
     ("E > rectangle > Cut, going UP into the base", ["plate_t + clearance"])],
    check="I: pocket floor to base top face = 9.500. From TOP (50% opacity) it sits between post and cradle.", view_label="VIEW: BOTTOM"))
pages.append(page("17", "Cable bend pocket", "Step 17 · " + SU, U("bend"),
    [("Create Sketch > base bottom face", None),
     ("2-Point Rectangle under the AirPods plug shaft: thin, reaching toward the back", None),
     ("Construction line down its middle (midpoint to midpoint, X)", None),
     ("D: width; origin to middle line", ["cable_w", "pods_x"]),
     ("D: origin to FRONT edge; origin to BACK edge", ["-front_y + plug_hole_t / 2", "-front_y - bend_r"]),
     ("FINISH, rename Bend pocket. E > Cut UP", ["relief_h"])],
    check="Shows 5.6, 18.4 and 1.2. Pocket 16.1 deep: the cable can bend under the plug.", view_label="VIEW: BOTTOM"))
pages.append(page("18", "Cable drop holes", "Step 18 · " + SU, U("holes"),
    [("Create Sketch > base bottom face, add the centre line", None),
     ("Center Rectangle behind the watch post (watch side)", None),
     ("Center Rectangle on the centre line, behind the stem", None),
     ("D both: X edge, Y edge", ["plug_hole_t", "plug_hole_w"]),
     ("D watch hole centre: X, Y", ["pods_x", "w_hole_y"]),
     ("D MagSafe hole centre: Y (centre ON centre line)", ["s_hole_y"]),
     ("FINISH, rename Drop holes. E > both > Extent All, UP > Cut", None)],
    check="From TOP: one hole right behind the post groove, one behind the stem foot. A USB-C plug fits.", view_label="VIEW: BOTTOM"))
pages.append(page("19", "Channels and back exit", "Step 19 · " + SU, U("chan"),
    [("Create Sketch > base bottom face, add the centre line", None),
     ("Slot > Center to Center: A watch hole to back, B across, C forward to bend pocket (snap ends)", None),
     ("D each slot width", ["cable_w"]),
     ("D slot positions", ["pods_x", "w_hole_y", "chan_y", "-front_y"]),
     ("2-Point Rectangle: exit, across the centre line, past the back edge. Symmetry about centre line", None),
     ("D exit: width, front edge, length 30", ["exit_w", "chan_y - cable_w / 2"]),
     ("FINISH, rename Channels. E > all regions > Cut UP", ["cable_w"])],
    check="BACK view: one 15.8 x 5.6 opening at the bottom centre. Nothing cuts into the plate pocket.", view_label="VIEW: BOTTOM"))
pages.append(page("20", "Foot pockets", "Step 20 · " + SU, U("feet"),
    [("Create Sketch > base bottom face", None),
     ("Centre line along Y + construction line along X through the origin", None),
     ("Center Diameter Circle near one corner", None),
     ("D: diameter, X, Y", ["foot_d", "foot_x", "foot_y"]),
     ("Mirror about the Y line, then both about the X line: 4 circles", None),
     ("FINISH, rename Feet. E > 4 circles > Cut UP", ["foot_pocket"]),
     ("Set Dock opacity back to 100%. Ctrl+S", None)],
    check="4 pockets, 10 wide, 2 deep, none touching a channel.", view_label="VIEW: BOTTOM"))

S4 = "Finish · bodies, looks, deliverables"
pages.append(page("21", "Steel plate body", "Step 21 · " + S4, U("plate"),
    [("ViewCube BOTTOM. Create Sketch > floor of the plate pocket", None),
     ("Project / Include > Project > the 4 pocket floor edges", None),
     ("Center Rectangle inside. D: edges", ["plate_l", "plate_w"]),
     ("D: gap to projected edges (left and front)", ["clearance"]),
     ("FINISH, rename Plate. E > inner rectangle, DOWN, New Body", ["plate_t"]),
     ("Rename the body Steel plate", None),
     ("Right-click Dock > Physical Material: PLA. Steel plate: Steel", None)],
    check="Steel plate Properties: volume 28,560 mm3, mass about 224 g.", view_label="VIEW: BOTTOM"))
pages.append(page("22", "Stand-ins for renders", "Step 22 · " + S4, v3d(22, None, "hero", 3.0, (0, 0, 70)),
    [("Browser: right-click Bodies > New Folder: Reference (not printed)", None),
     ("Phone: sketch on pad front face, Center Rectangle on pad centre", ["phone_h", "phone_w"]),
     ("Project Origin > X axis, Parallel long edge to it. Sketch fillet corners", ["phone_corner_r"]),
     ("E forward, New Body. Fillet front and back loops", ["phone_t", "phone_edge_r"]),
     ("MagSafe puck: circle on pocket floor, Concentric. E forward, New Body", ["puck_d", "puck_t"]),
     ("Watch puck: same on the watch pocket floor", ["watch_d", "watch_t"]),
     ("AirPods: rectangle on well floor. E up, New Body. Fillet 8", ["pods_w", "pods_t", "pods_h"])],
    check="FRONT view: phone bottom 14.5 above the post and 17.0 above the AirPods case.", view_label="3D VIEW",
    note="Stand-ins only, made from parameters. Never insert downloaded models."))
pages.append(page("23.1", "Appearances and renders", "Step 23 · " + S4, v3d(22, None, "hero", 3.0, (0, 0, 70)),
    [("A (Appearance), Apply To Bodies: matte off-white plastic on Dock", None),
     ("Apply To Faces: grey anodized aluminium on stem, hub, pad", None),
     ("Workspace switcher > RENDER. Scene Settings: Photo Booth, background 17181B", None),
     ("Named Views: Hero, Front StandBy, Side, Rear structure", None),
     ("Render (teapot): 1920 x 1080, Local, Final. Save each PNG", None)],
    check="4 PNG renders that look like the concept views.", view_label="3D VIEW"))
pages.append(page("23.2", "Drawing and export", "Step 23 · " + S4, v3d(22, None, "rear34", 3.0, (0, 10, 70)),
    [("Hide the Reference folder. File > New Drawing > From Design: Dock, ISO, mm, A3", None),
     ("Base view FRONT 1:2, then projected TOP, RIGHT, ISO", None),
     ("Section view through the centre line (stem, plate pocket, exit)", None),
     ("Dimension: 220, 100, 22, 126.8, 15 deg, pad 63.4, post 35.5, cradle 69.6 x 30.7", None),
     ("Fill title block. OUTPUT > Export PDF", None),
     ("File > Export .f3d. Right-click Dock > Save As Mesh: STL, mm, High", None)],
    check="Deliverables: 4 PNG, drawing PDF, .f3d, STL. Every sketch black, 100 parameters.", view_label="3D VIEW"))

for i, pg in enumerate(pages):
    open(os.path.join(OUT, f"b2_{i:02d}.svg"), "w").write(pg)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>']
html += pages; html.append("</body></html>")
open(os.path.join(OUT, "booklet2.html"), "w").write("".join(html))
print("pages", len(pages))
