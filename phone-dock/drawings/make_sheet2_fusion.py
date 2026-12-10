"""Sheet 2 (sections and details) laid out like the Fusion 360 drawing.

Front view top left with three vertical cut lines. Sections A-A (AirPods cradle),
B-B (watch post) and C-C (stem and pad) sit to its right, level with it.
Bottom view (feet) and detail D (pad, 1:1) below. Notes bottom left.

Run: python3 make_sheet2_fusion.py <out_dir>  -> sheet2-fusion.svg / .html
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_sheet1_fusion as s1
from make_sheet1_fusion import (P, T, INK, f, round_poly, rect, circle_pts, ellipse_pts, pill_pts,
                                front_base, front_post, front_cradle, stem_halfwidth, yz, B, up, nf,
                                View, MirrorView, FSheet, cross)

bt, bl, bw = P["base_t"], P["base_l"], P["base_w"]
WX, PX, FY = P["watch_x"], P["pods_x"], P["front_y"]
sr, fr = P["soft_r"], P["fillet_r"]
ch = P["base_chamfer"]
S = 0.5


# ---------- helpers ----------
def vdim_at(v, a, b, xs, text):
    A, Bp = v.p(*a), v.p(*b)
    if xs >= max(A[0], Bp[0]):
        off = xs - max(A[0], Bp[0])
    else:
        off = xs - min(A[0], Bp[0])
    v.dim(a, b, off, text, False)


def hdim_at(v, a, b, ys, text):
    A, Bp = v.p(*a), v.p(*b)
    if ys <= min(A[1], Bp[1]):
        off = min(A[1], Bp[1]) - ys
    else:
        off = max(A[1], Bp[1]) - ys
    v.dim(a, b, off, text, True)


def L(u, n):
    """Point on the pad: u along the pad face (up), n out of the face (forward)."""
    return yz(B, (u, up), (n, nf))


def base_section():
    return round_poly([(-bw / 2 + ch, 0), (bw / 2 - ch, 0), (bw / 2, ch), (bw / 2, bt), (-bw / 2, bt), (-bw / 2, ch)],
                      [0, 0, 0, sr, sr, 0])


def cut_line(sh, v, x, z0, z1, letter):
    """Vertical cutting plane in the front view, arrows pointing right (view from the left)."""
    v.cl((x, z0), (x, z1))
    for z in (z0, z1):
        X, Y = v.p(x, z)
        sh.add(f'<line x1="{X:.2f}" y1="{Y - 3:.2f}" x2="{X:.2f}" y2="{Y + 3:.2f}" stroke="{INK}" stroke-width="0.7"/>' if False else "")
        Y2 = Y
        sh.add(f'<line x1="{X:.2f}" y1="{Y2:.2f}" x2="{X + 6:.2f}" y2="{Y2:.2f}" stroke="{INK}" stroke-width="0.35"/>')
        sh.add(f'<path d="M{X + 8.5:.2f},{Y2:.2f} L{X + 5.5:.2f},{Y2 - 1:.2f} L{X + 5.5:.2f},{Y2 + 1:.2f} Z" fill="{INK}"/>')
        sh.text(X + 4, Y2 + (-1.8 if z == z1 else 4.6), letter, 4.2, "middle", "bold")
    X0, Y0 = v.p(x, z0); X1, Y1 = v.p(x, z1)
    sh.add(f'<line x1="{X0:.2f}" y1="{Y0:.2f}" x2="{X0:.2f}" y2="{Y0 - 5:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    sh.add(f'<line x1="{X1:.2f}" y1="{Y1:.2f}" x2="{X1:.2f}" y2="{Y1 + 5:.2f}" stroke="{INK}" stroke-width="0.7"/>')


def front_view(v):
    front_base(v)
    pad_ry = P["pad_d"] / 2 * math.cos(T) + P["pad_t"] * math.sin(T) / 2
    pad_cz = P["pad_z"] + P["pad_t"] * math.sin(T) / 2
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
    return pad_cz + pad_ry


# ---------- section shapes (model Y, Z) ----------
def section_a(v):
    v.hatch(base_section())
    c0, c1 = FY - P["cradle_w"] / 2, FY + P["cradle_w"] / 2
    w0, w1 = FY - P["well_w"] / 2, FY + P["well_w"] / 2
    s0, s1_ = FY - P["usb_t"] / 2, FY + P["usb_t"] / 2
    zf, zt = P["well_z"], P["cradle_h"]
    zs = zf - (P["plug_l"] - P["plug_tip"])
    pts = [(c0, bt + 0.01), (c0, zt), (w0, zt), (w0, zf), (s0, zf), (s0, zs), (s1_, zs), (s1_, zf), (w1, zf),
           (w1, zt), (c1, zt), (c1, bt + 0.01)]
    v.hatch(round_poly(pts, [0, sr, 0, 0, 0, 0, 0, 0, 0, 0, sr, 0]))
    # plug shaft continues into the base: white it out
    v.vis([(s0, zs), (s1_, zs), (s1_, bt + 0.6), (s0, bt + 0.6)], fill="#fff")
    v.vis([(s0, bt - 0.3), (s0, zs), (s1_, zs), (s1_, bt - 0.3)], closed=False, fill="none")
    return dict(c0=c0, c1=c1, w0=w0, w1=w1, s0=s0, s1=s1_, zf=zf, zt=zt, zs=zs)


def section_b(v):
    v.hatch(base_section())
    r = P["post_d"] / 2
    yf, yb = FY - r, FY + r
    face = P["post_face"]
    floor = face + P["watch_t"]
    zw, pr, zt = P["watch_z"], P["post_pocket"] / 2, P["post_h"]
    cz0, cz1 = P["chin_z"] - P["chin_t"], P["chin_z"]
    hz0 = P["watch_hole_z"] - P["usb_t"] / 2
    hz1 = P["watch_hole_z"] + P["usb_t"] / 2
    g = P["groove_w"]
    low = [(yf, bt + 0.01), (yf, cz0), (face - P["chin_d"], cz0), (face - P["chin_d"], cz1), (yf, cz1),
           (yf, zw - pr), (floor, zw - pr), (floor, hz0), (yb - g, hz0), (yb - g, bt + 0.01)]
    v.hatch(low)
    top = [(floor, hz1), (floor, zw + pr), (yf, zw + pr), (yf, zt), (yb, zt), (yb, hz1)]
    v.hatch(round_poly(top, [0, 0, 0, 3 * fr, 3 * fr, 0]))
    # groove cut into the back of the post down to the base
    v.vis([(yb - g, bt), (yb, bt)], closed=False)
    return dict(yf=yf, yb=yb, face=face, floor=floor, zw=zw, pr=pr, zt=zt, cz0=cz0, cz1=cz1, hz0=hz0, hz1=hz1, g=g)


def section_c(v, with_base=True):
    if with_base:
        v.hatch(base_section())
    pr_, pk = P["pad_d"] / 2, P["pad_pocket"] / 2
    pb, pt = P["pad_back"], P["pad_t"]
    h0 = -(P["pad_hole_r"] + P["usb_t"] / 2)      # lower edge of hole (along u)
    h1 = -(P["pad_hole_r"] - P["usb_t"] / 2)      # upper edge
    hd, st = P["hub_d"] / 2, P["stem_t"]
    gd = P["groove_w"]
    tc = st / math.cos(T)
    # lower stem: front strip only (open groove behind), from base top up to the hole
    A = (P["stem_y"], bt)
    Ab = (P["stem_y"] + (st - gd) / math.cos(T), bt)
    v.hatch([A, L(h0, 0), L(h0, -(st - gd)), Ab])
    # upper stem + hub block
    v.hatch(round_poly([L(h1, 0), L(hd, 0), L(hd, -P["hub_t"]), L(h1, -st)], [0, 0, sr, 0]))
    # pad: lower rim piece and upper L piece (hole splits the back plate)
    v.hatch(round_poly([L(-pr_, 0), L(h0, 0), L(h0, pt), L(-pr_, pt)], [fr, 0, 0, fr]))
    v.hatch(round_poly([L(h1, 0), L(pr_, 0), L(pr_, pt), L(pk, pt), L(pk, pb), L(h1, pb)], [0, fr, fr, 0, 0, 0]))
    # groove outline behind the stem
    D = (P["stem_y"] + tc, bt)
    v.vis([Ab, D], closed=False)
    v.vis([D, L(h0, -st)], closed=False, fill="none")
    return dict(A=A, Ab=Ab, D=D, h0=h0, h1=h1, pr=pr_, pk=pk, pb=pb, pt=pt, hd=hd, st=st, gd=gd)


def build():
    sh = FSheet(2, 2, "", "1:2")

    # ---------------- FRONT VIEW with cut lines ----------------
    vf = View(sh, 85, 118, S)
    top = front_view(vf)
    cut_line(sh, vf, PX, -8, P["cradle_h"] + 10, "A")
    cut_line(sh, vf, WX, -8, P["post_h"] + 10, "B")
    cut_line(sh, vf, 0, -8, top + 6, "C")

    lab = lambda x, y, t, s="": (sh.text(x, y, t, 3.8, "middle", "bold"), s and sh.text(x, y + 5, s, 3.0, "middle"))

    # ---------------- SECTION A-A ----------------
    v = MirrorView(sh, 180, 118, S)
    a = section_a(v)
    ys_top = v.p(0, a["zt"])[1]
    hdim_at(v, (a["w0"], a["zt"]), (a["w1"], a["zt"]), ys_top - 6, f(P["well_w"]))
    hdim_at(v, (a["c0"], a["zt"]), (a["w0"], a["zt"]), ys_top - 6, f(P["wall"]))
    hdim_at(v, (a["s0"], a["zf"]), (a["s1"], a["zf"]), ys_top - 13, f(P["usb_t"]))
    xr = v.p(-bw / 2, 0)[0] + 7
    vdim_at(v, (-bw / 2, 0), (a["w0"], a["zf"]), xr, f(a["zf"]))
    vdim_at(v, (a["w0"], a["zf"]), (a["c0"], a["zt"]), xr, f(P["well_depth"]))
    xl = v.p(bw / 2, 0)[0] - 7
    vdim_at(v, (a["s1"], a["zs"]), (a["s1"], a["zf"]), xl, f(a["zf"] - a["zs"]))
    lab(180, 132, "SECTION A-A", "AIRPODS CRADLE")

    # ---------------- SECTION B-B ----------------
    v = MirrorView(sh, 262, 118, S)
    b = section_b(v)
    xr = v.p(-bw / 2, 0)[0]
    vdim_at(v, (b["face"] - P["chin_d"], b["cz0"]), (b["face"] - P["chin_d"], b["cz1"]), v.p(b["face"] - P["chin_d"], 0)[0] + 4, f(P["chin_t"]))
    vdim_at(v, (b["floor"], b["zw"] - b["pr"]), (b["floor"], b["zw"] + b["pr"]), xr + 6, f(P["post_pocket"]))
    vdim_at(v, (-bw / 2, 0), (b["face"] - P["chin_d"], b["cz1"]), xr + 13, f(P["chin_z"]))
    vdim_at(v, (-bw / 2, 0), (b["yf"], b["zw"]), xr + 20, f(b["zw"]))
    ys_post = v.p(0, b["zt"])[1]
    hdim_at(v, (b["face"], b["zw"] + b["pr"]), (b["floor"], b["zw"] + b["pr"]), ys_post - 6, f(P["watch_t"]))
    hdim_at(v, (b["face"] - P["chin_d"], b["cz0"]), (b["face"], b["cz0"]), v.p(0, b["cz0"])[1] + 5, f(P["chin_d"]))
    hdim_at(v, (b["yb"] - b["g"], bt), (b["yb"], bt), v.p(0, 0)[1] + 6, f(b["g"]))
    v.cl((FY, bt - 4), (FY, b["zt"] + 5))
    v.cl((b["yf"] - 6, b["zw"]), (b["yb"] + 4, b["zw"]))
    lab(262, 132, "SECTION B-B", "WATCH POST")

    # ---------------- SECTION C-C ----------------
    v = MirrorView(sh, 352, 118, S)
    c = section_c(v)
    xr = v.p(-bw / 2, 0)[0] + 8
    vdim_at(v, (-bw / 2, 0), B, xr, f(P["pad_z"]))
    v.cl(L(-c["pr"] - 5, c["pt"] / 2), L(c["pr"] + 5, c["pt"] / 2))
    # detail D circle
    DC = v.p(*L(-3, -3)); RD = 22.5
    sh.add(f'<circle cx="{DC[0]:.2f}" cy="{DC[1]:.2f}" r="{RD}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    sh.text(DC[0] - RD - 1, DC[1] - RD + 3, "D", 4.2, "end", "bold")
    lab(352, 132, "SECTION C-C", "STEM, HUB AND PAD")

    # ---------------- BOTTOM VIEW ----------------
    v = View(sh, 85, 185, S)
    m = lambda pts: [(-x, y) for x, y in pts]
    v.vis(pill_pts(bl, bw))
    v.vis(pill_pts(bl - 2 * ch, bw - 2 * ch), fill="none")
    fx, fyy, fd = P["foot_x"], P["foot_y"], P["foot_d"]
    for sx in (-1, 1):
        for sy in (-1, 1):
            v.vis(circle_pts(sx * fx, sy * fyy, fd / 2))
            cross(v, sx * fx, sy * fyy, fd / 2 + 3)
    v.cl((-bl / 2 - 6, 0), (bl / 2 + 6, 0)); v.cl((0, -bw / 2 - 6), (0, bw / 2 + 6))
    hdim_at(v, (-fx, fyy), (fx, fyy), v.p(0, bw / 2)[1] - 7, f(2 * fx))
    vdim_at(v, (fx, -fyy), (fx, fyy), v.p(bl / 2, 0)[0] + 7, f(2 * fyy))
    a45 = math.radians(45)
    v.leader((fx - fd / 2 * math.cos(a45), -fyy - fd / 2 * math.sin(a45)), (-12, 14),
             f"4x Ø{f(fd)} x {f(P['foot_depth'])} DEEP", "end")
    lab(85, 222, "BOTTOM VIEW", "RUBBER FOOT POCKETS")

    # ---------------- DETAIL D (1:1) ----------------
    vd = MirrorView(sh, 0, 0, 1.0)
    cen = L(-3, -3)
    CX, CY, R = 300, 187, 45
    vd.ox = CX + cen[0]
    vd.oy = CY + cen[1]
    sh.add(f'<clipPath id="detD"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath><g clip-path="url(#detD)">')
    section_c(vd, with_base=False)
    vd.cl(L(-c["pr"] - 6, c["pt"] / 2), L(c["pr"] + 6, c["pt"] / 2))
    sh.add("</g>")
    sh.add(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    DIMS = [((-c["pk"], c["pt"]), (c["pk"], c["pt"]), 8, f(P["pad_pocket"])),
            ((c["pr"], c["pb"]), (c["pr"], c["pt"]), 7, f(P["mag_t"])),
            ((c["pr"], 0), (c["pr"], c["pt"]), 17, f(P["pad_t"])),
            ((-c["hd"], -P["hub_t"]), (c["hd"], -P["hub_t"]), -8, f(P["hub_d"])),
            ((c["hd"], 0), (c["hd"], -P["hub_t"]), 6, f(P["hub_t"])),
            ((c["h0"], -c["st"]), (c["h1"], -c["st"]), -8, f(P["usb_t"])),
            ((-P["pad_hole_r"], c["pt"]), (0, c["pt"]), 16, f(P["pad_hole_r"]))]
    for p0, p1, off, t in DIMS:
        vd.dim(L(*p0), L(*p1), off, t)
    lab(CX - R - 38, CY, "DETAIL D (1:1)", "MAGSAFE POCKET AND CABLE HOLE")

    # ---------------- NOTES ----------------
    notes = [("SECTIONS AND DETAILS", True), ("SCALE 1:2 UNLESS STATED, DETAIL D 1:1", False),
             ("A-A: AIRPODS CRADLE, BLIND USB-C SOCKET 14 DEEP", False),
             ("B-B: WATCH CHARGER POCKET AND CHIN REST", False),
             ("C-C: STEM, HUB AND MAGSAFE POCKET", False),
             ("FOUR RUBBER FEET Ø10 x 3, PRESSED INTO 2 DEEP POCKETS", False)]
    for i, (t, bld) in enumerate(notes):
        sh.text(20, 248 + i * 5.6, t, 3.0, weight="bold" if bld else "normal")
    return sh


if __name__ == "__main__":
    OUT = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    sh = build()
    svg = sh.svg()
    open(os.path.join(OUT, "sheet2-fusion.svg"), "w").write(svg)
    open(os.path.join(OUT, "sheet2-fusion.html"), "w").write(
        '<!doctype html><html><head><meta charset="utf-8"><style>@page{size:420mm 297mm;margin:0}body{margin:0}'
        'svg{display:block}</style></head><body>' + svg + "</body></html>")
    print("ok")
