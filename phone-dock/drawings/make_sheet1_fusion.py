"""Sheet 1 laid out like the Fusion 360 drawing (ISO template, A3, first angle).

Front view top left, top view below it, left side view to its right, iso top right,
notes left of the title block. Use it as a reference to copy dimensions from.

Run: python3 make_sheet1_fusion.py <out_dir>  -> sheet1-fusion.svg / .html
"""
import math, os, sys, tempfile

OUT = sys.argv[1] if __name__ == "__main__" else None
# make_drawings wants an output folder in argv; give it a temp one
_argv = sys.argv
sys.argv = [sys.argv[0], tempfile.mkdtemp()]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import types
md = types.ModuleType("make_drawings")
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_drawings.py")).read()
_src = _src.split("sheets = [sheet1()")[0]
_src = _src.replace('sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))',
                    'sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))')
md.__dict__["__file__"] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_drawings.py")
exec(compile(_src, "make_drawings.py", "exec"), md.__dict__)
sys.modules["make_drawings"] = md
sys.argv = _argv
from make_drawings import (P, T, INK, LC, f, round_poly, rect, circle_pts, ellipse_pts,
                           pill_pts, hull, front_base, front_post, front_cradle, stem_halfwidth,
                           yz, B, up, nf, View)

bt, bl, bw = P["base_t"], P["base_l"], P["base_w"]
WX, PX, FY = P["watch_x"], P["pods_x"], P["front_y"]
sr, fr = P["soft_r"], P["fillet_r"]
S = 0.5
BLUE = "#1d5fd6"


class FSheet(md.Sheet):
    """A3 sheet with the Fusion ISO border, zones and title block."""

    def frame(self):
        a = self.add
        a(f'<rect x="10" y="10" width="400" height="277" fill="none" stroke="{INK}" stroke-width="0.5"/>')
        a(f'<rect x="5" y="5" width="410" height="287" fill="none" stroke="{INK}" stroke-width="0.25"/>')
        for i in range(8):
            x = 10 + 50 * i
            if i:
                a(f'<line x1="{x}" y1="5" x2="{x}" y2="10" stroke="{INK}" stroke-width="0.25"/>')
                a(f'<line x1="{x}" y1="287" x2="{x}" y2="292" stroke="{INK}" stroke-width="0.25"/>')
            self.text(x + 25, 8.9, str(i + 1), 2.8, "middle")
            self.text(x + 25, 291, str(i + 1), 2.8, "middle")
        h = 277 / 6
        for j in range(6):
            y = 10 + h * j
            if j:
                a(f'<line x1="5" y1="{y:.2f}" x2="10" y2="{y:.2f}" stroke="{INK}" stroke-width="0.25"/>')
                a(f'<line x1="410" y1="{y:.2f}" x2="415" y2="{y:.2f}" stroke="{INK}" stroke-width="0.25"/>')
            L = "ABCDEF"[j]
            self.text(7.5, y + h / 2 + 1, L, 2.8, "middle")
            self.text(412.5, y + h / 2 + 1, L, 2.8, "middle")
        # Fusion ISO title block
        x0, y0, w, hh = 225, 240, 185, 47
        a(f'<rect x="{x0}" y="{y0}" width="{w}" height="{hh}" fill="#fff" stroke="{INK}" stroke-width="0.5"/>')
        c1, c2, c3 = x0 + 25, x0 + 60, x0 + 125
        r1, r2, r3 = y0 + 10.5, y0 + 21, y0 + 31.5
        line = lambda x1, y1, x2, y2: a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="0.3"/>')
        line(x0, r1, x0 + w, r1)
        line(c2, r2, x0 + w, r2)
        line(c2, y0, c2, y0 + hh)
        line(c1, y0, c1, r1)
        line(c3, y0, c3, y0 + hh)
        line(c3, r3, x0 + w, r3)
        line(c3 + 10, r3, c3 + 10, y0 + hh)
        line(x0 + w - 15, r3, x0 + w - 15, y0 + hh)
        lab = lambda x, y, t: self.text(x + 1, y + 2.6, t, 1.9)
        val = lambda x, y, t, s=3.4: self.add(
            f'<text x="{x + 1:.2f}" y="{y + 8.3:.2f}" font-size="{s}" font-family="Arial, Helvetica, sans-serif" fill="{BLUE}">{t}</text>')
        lab(x0, y0, "Dept."); val(x0, y0, "Design &amp; Eng.", 2.6)
        lab(c1, y0, "Technical reference"); val(c1, y0, "DESE40003", 3.0)
        lab(c2, y0, "Created by"); val(c2, y0, "Rohan Sharma 10/12/2026", 3.2)
        lab(c3, y0, "Approved by")
        lab(c2, r1, "Document type"); val(c2, r1, "Detail drawing")
        lab(c3, r1, "Document status"); val(c3, r1, "Released")
        lab(c2, r2, "Title"); val(c2, r2, "3-in-1 Charging Dock")
        lab(c3, r2, "DWG No."); val(c3, r2, "DOCK-001")
        lab(c3, r3, "Rev."); val(c3, r3, "A")
        lab(c3 + 10, r3, "Date of issue"); val(c3 + 10, r3, "10/12/2026", 3.0)
        lab(x0 + w - 15, r3, "Sheet"); val(x0 + w - 15, r3, f"{self.num}/{self.total}")


class MirrorView(View):
    """Left side view: looking along +X, so back (+Y) is on the left."""

    def p(self, x, y):
        return (self.ox - self.s * x, self.oy - self.s * y)


def cross(v, x, y, size=4):
    v.cl((x - size, y), (x + size, y))
    v.cl((x, y - size), (x, y + size))


def build():
    sh = FSheet(1, 2, "", "1:2")

    # ---------------- FRONT VIEW (top left) ----------------
    v = sh.view(100, 125, S)
    front_base(v)
    pad_ry = P["pad_d"] / 2 * math.cos(T) + P["pad_t"] * math.sin(T) / 2
    pad_cz = P["pad_z"] + P["pad_t"] * math.sin(T) / 2
    top = pad_cz + pad_ry
    zb = pad_cz - pad_ry
    stem = [(-stem_halfwidth(bt) - P["stem_blend"], bt), (-stem_halfwidth(bt), bt), (-stem_halfwidth(zb + 2), zb + 2),
            (stem_halfwidth(zb + 2), zb + 2), (stem_halfwidth(bt), bt), (stem_halfwidth(bt) + P["stem_blend"], bt)]
    v.vis(round_poly(stem, [0, P["stem_blend"], 0, 0, P["stem_blend"], 0]), closed=False)
    v.vis(ellipse_pts(0, pad_cz, P["pad_d"] / 2, pad_ry))
    pc = P["pad_z"] + P["pad_t"] * math.sin(T)
    v.vis(ellipse_pts(0, pc, P["pad_pocket"] / 2, P["pad_pocket"] / 2 * math.cos(T)))
    front_post(v)
    v.vis(circle_pts(WX, P["watch_z"], P["post_pocket"] / 2))
    v.vis(rect(WX, P["chin_z"] - P["chin_t"] / 2, P["chin_w"], P["chin_t"]))
    front_cradle(v)
    v.hid(rect(PX, P["well_z"] + P["well_depth"] / 2, P["well_l"], P["well_depth"]))
    v.hid(rect(PX, (P["well_z"] - (P["plug_l"] - P["plug_tip"]) + P["well_z"]) / 2, P["usb_w"], P["plug_l"] - P["plug_tip"]))
    # centre lines
    v.cl((WX, -6), (WX, P["post_h"] + 6))
    v.cl((PX, bt - 4), (PX, P["cradle_h"] + 6))
    v.cl((0, zb - 4), (0, top + 6))
    v.cl((-P["pad_d"] / 2 - 6, pad_cz), (P["pad_d"] / 2 + 6, pad_cz))
    cross(v, WX, P["watch_z"], P["post_pocket"] / 2 + 4)
    cl_, ch_ = P["cradle_l"], P["cradle_h"]
    # dimensions
    v.dim((-bl / 2, 0), (-bl / 2, bt), -6, "22", False)
    v.dim((-bl / 2, 0), (WX - P["post_d"] / 2, P["post_h"]), -14, f(P["post_h"]), False)
    v.dim((bl / 2, 0), (PX + cl_ / 2, ch_), 6, f(ch_), False)
    v.dim((bl / 2, 0), (0, top), 14, f(top), False)
    v.dim((PX - cl_ / 2, ch_), (PX + cl_ / 2, ch_), 6, f(cl_), True)
    v.dim((-P["pad_d"] / 2, pad_cz), (P["pad_d"] / 2, pad_cz), pad_ry * S + 6, f(P["pad_d"]), True)
    v.dim((-bl / 2, 0), (bl / 2, 0), -10, "220", True)
    v.dim((-bl / 2, 0), (WX, 0), -18, f(bl / 2 + WX), True)
    v.dim((PX + cl_ / 2, bt), (bl / 2, 0), -18, f(bl / 2 - PX - cl_ / 2), True)

    # ---------------- TOP VIEW (below front) ----------------
    v = sh.view(100, 190, S)
    v.vis(pill_pts(bl, bw), fill="#fff")
    v.vis(round_poly(rect(PX, FY, P["cradle_l"], P["cradle_w"]), 2 * P["wall"]))
    v.vis(round_poly(rect(PX, FY, P["well_l"], P["well_w"]), 2 * P["wall"]))
    v.vis(rect(PX, FY, P["usb_w"], P["usb_t"]))
    v.vis(circle_pts(WX, FY, P["post_d"] / 2))
    face = P["post_face"]
    v.vis(rect(WX, face - P["chin_d"] / 2, P["chin_w"], P["chin_d"]))
    tc = P["stem_t"] / math.cos(T)
    stem_pl = hull([(-P["stem_base"] / 2, P["stem_y"]), (P["stem_base"] / 2, P["stem_y"]),
                    (-P["stem_base"] / 2, P["stem_y"] + tc), (P["stem_base"] / 2, P["stem_y"] + tc),
                    (-P["stem_top"] / 2, B[0] + P["stem_t"] * math.cos(T)), (P["stem_top"] / 2, B[0] + P["stem_t"] * math.cos(T))])
    v.vis(stem_pl)
    sT = math.sin(T)
    hb = B[0] + P["hub_t"] * math.cos(T)
    v.vis(hull(ellipse_pts(0, B[0], P["hub_d"] / 2, P["hub_d"] / 2 * sT) + ellipse_pts(0, hb, P["hub_d"] / 2, P["hub_d"] / 2 * sT)))
    pf = B[0] - P["pad_t"] * math.cos(T)
    v.vis(hull(ellipse_pts(0, B[0], P["pad_d"] / 2, P["pad_d"] / 2 * sT) + ellipse_pts(0, pf, P["pad_d"] / 2, P["pad_d"] / 2 * sT)))
    cross(v, WX, FY, P["post_d"] / 2 + 4)
    cross(v, PX, FY, 6)
    cross(v, -bl / 2 + bw / 2, 0, 5)
    cross(v, bl / 2 - bw / 2, 0, 5)
    hx = bl / 2 - bw / 2
    v.dim((-hx, -bw / 2), (WX, FY), -27, "35", False)
    v.dim((-hx, -bw / 2), (-hx, bw / 2), -37, "100", False)
    v.dim((PX + cl_ / 2, FY - P["cradle_w"] / 2), (PX + cl_ / 2, FY + P["cradle_w"] / 2), 18, f(P["cradle_w"]), False)
    a45 = math.radians(45)
    v.leader((hx + bw / 2 * math.cos(a45), bw / 2 * math.sin(a45)), (10, -8), "R50")
    v.leader((WX - P["post_d"] / 2 * math.cos(a45), FY - P["post_d"] / 2 * math.sin(a45)), (-4, 18), f"Ø{f(P['post_d'])}", "end")

    # ---------------- LEFT SIDE VIEW (right of front) ----------------
    v = MirrorView(sh, 232, 125, S)
    ch = P["base_chamfer"]
    v.vis(round_poly([(-bw / 2 + ch, 0), (bw / 2 - ch, 0), (bw / 2, ch), (bw / 2, bt), (-bw / 2, bt), (-bw / 2, ch)], [0, 0, 0, sr, sr, 0]))
    A = (P["stem_y"], bt); D = (P["stem_y"] + tc, bt)
    Bk = yz(B, (-P["stem_t"], nf))
    v.vis([A, B, Bk, D])
    hub = [yz(B, (P["hub_d"] / 2, up)), yz(B, (P["hub_d"] / 2, up), (-P["hub_t"], nf)),
           yz(B, (-P["hub_d"] / 2, up), (-P["hub_t"], nf)), yz(B, (-P["hub_d"] / 2, up))]
    v.vis(round_poly(hub, [0, sr, sr, 0]))
    pad = [yz(B, (P["pad_d"] / 2, up)), yz(B, (P["pad_d"] / 2, up), (P["pad_t"], nf)),
           yz(B, (-P["pad_d"] / 2, up), (P["pad_t"], nf)), yz(B, (-P["pad_d"] / 2, up))]
    v.vis(round_poly(pad, fr))
    cr = [(FY - P["cradle_w"] / 2, bt), (FY - P["cradle_w"] / 2, ch_), (FY + P["cradle_w"] / 2, ch_), (FY + P["cradle_w"] / 2, bt)]
    v.hid(cr, closed=False)
    r = P["post_d"] / 2
    post = [(FY - r, bt), (FY - r, P["post_h"]), (FY + r, P["post_h"]), (FY + r, bt)]
    v.vis(round_poly(post, [0, 3 * fr, 3 * fr, 0]), closed=False)
    v.vis(rect(face - P["chin_d"] / 2, P["chin_z"] - P["chin_t"] / 2, P["chin_d"], P["chin_t"]))
    v.cl(yz(B, (-P["pad_d"] / 2 - 5, up)), yz(B, (P["pad_d"] / 2 + 5, up)))
    # 75 degree angle at the back foot of the stem (sheet coords)
    Dp = v.p(*D); Bp = v.p(*Bk)
    a1 = -math.pi                                # along base toward the back (sheet left)
    a2 = math.atan2(Bp[1] - Dp[1], Bp[0] - Dp[0])
    R = 16
    p1 = (Dp[0] + R * math.cos(a1), Dp[1] + R * math.sin(a1))
    p2 = (Dp[0] + R * math.cos(a2), Dp[1] + R * math.sin(a2))
    sh.add(f'<line x1="{Dp[0]:.2f}" y1="{Dp[1]:.2f}" x2="{Dp[0] - R - 3:.2f}" y2="{Dp[1]:.2f}" stroke="{INK}" stroke-width="0.18"/>')
    sh.add(f'<path d="M{p1[0]:.2f},{p1[1]:.2f} A{R},{R} 0 0 1 {p2[0]:.2f},{p2[1]:.2f}" fill="none" stroke="{INK}" stroke-width="0.18"/>')
    am = (a1 + a2) / 2
    sh.text(Dp[0] + (R + 4) * math.cos(am), Dp[1] + (R + 4) * math.sin(am) + 1, f"{f(90 - P['tilt'])}°", 3.0, "middle")
    v.dim(yz(B, (-P["pad_d"] / 2, up), (P["pad_t"], nf)), yz(B, (P["pad_d"] / 2, up), (P["pad_t"], nf)), 8, f(P["pad_d"]))

    # ---------------- ISO VIEW (top right) ----------------
    sh.add(f'<rect x="290" y="18" width="112" height="100" fill="#f3f5f8" stroke="{INK}" stroke-width="0.25" stroke-dasharray="2 1"/>')
    sh.text(346, 64, "ISO VIEW", 4, "middle", "bold")
    sh.text(346, 71, "Shaded, scale 1:3", 3.2, "middle")
    sh.text(346, 77, "(Fusion draws this one for you)", 2.8, "middle")

    # ---------------- NOTES (left of title block) ----------------
    notes = [("3-IN-1 CHARGING DOCK (PHONE STAND)", True), ("FIRST ANGLE PROJECTION", True),
             ("SCALE 1:2 (ISO VIEW 1:3)", True), ("", False), ("NOTES", True),
             ("1. ALL DIMENSIONS IN mm UNLESS STATED.", False),
             ("2. GENERAL TOLERANCE ±0.2 mm, ANGLES ±0.5°.", False),
             ("3. MATERIAL: PLA, 3D PRINTED, 0.2 mm LAYERS, 20% INFILL.", False),
             ("4. UNDIMENSIONED EDGES R2, OUTER EDGES R3.", False),
             ("5. POST AND CRADLE CENTRES 55 mm EACH SIDE OF CENTRE.", False),
             ("6. SIZES DRIVEN BY USER PARAMETERS FROM PUBLISHED", False),
             ("    DEVICE SPECS.", False)]
    for i, (t, b) in enumerate(notes):
        sh.text(178, 160 + i * 5.6, t, 3.0, weight="bold" if b else "normal")
    return sh



if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    sh = build()
    svg = sh.svg()
    open(os.path.join(OUT, "sheet1-fusion.svg"), "w").write(svg)
    open(os.path.join(OUT, "sheet1-fusion.html"), "w").write(
        '<!doctype html><html><head><meta charset="utf-8"><style>@page{size:420mm 297mm;margin:0}body{margin:0}'
        'svg{display:block}</style></head><body>' + svg + "</body></html>")
    print("ok")
