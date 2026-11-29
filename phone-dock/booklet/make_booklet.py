"""Lego-style CAD instruction booklet for the floating-pad dock.

Each page: big step number, the model so far (grey) with the new feature (orange),
"DO" chips (the Fusion actions), "TYPE" chips (parameter names to type), and a small
sketch inset with the parameter names on the dimensions.
Run: python3 make_booklet.py <out_dir>   then   node print_booklet.cjs <out_dir>
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

def load(path, marker):
    src = open(path).read()
    src = src[:src.index(marker)]
    ns = {"__file__": path, "__name__": "lib"}
    argv = sys.argv; sys.argv = [path, os.path.join(OUT, "_tmp")]
    exec(compile(src, path, "exec"), ns)
    sys.argv = argv
    return ns

G = load(os.path.join(ROOT, "render", "gen.py"), "# ---------- views ----------")
D = load(os.path.join(ROOT, "drawings", "make_drawings.py"), "# =========================================================\n# SHEET 1")
P = G["P"]; P0 = dict(P)
math_T = G["T"]

GREY = dict(BODY="#DCD9D4", BODY_SH="#ABA7A0", BODY_DK="#8E8A84", BODY_TOP="#ECEAE6", STEM="#CFCCC6", STEM_SH="#94908A")
ACC = dict(BODY="#F7A83A", BODY_SH="#C47410", BODY_DK="#A55F06", BODY_TOP="#FFC466", STEM="#F7A83A", STEM_SH="#C47410")
ACC_HEX, ACC_DARK, INK, MUTED = "#F28C18", "#B35F00", "#1B1B1E", "#6B6862"


def paint(pal):
    for k, v in pal.items():
        G[k] = v


def acc(fn, *a, **kw):
    paint(ACC); fn(*a, **kw); paint(GREY)

def make_view(cam, k, center, W=960, H=880):
    r, u, d = G["CAMS"][cam]
    v = G["View"](cam, k, 0, 0)
    v.cx = W/2 - k * G["dot"](center, r)
    v.cy = H/2 + k * G["dot"](center, u)
    v.W, v.H = W, H
    return v

def inner(svg):
    a = svg.index(">") + 1
    return svg[a:svg.rindex("</svg>")]

# ---------- model state helpers ----------
place, circle, rrect, add, mul = G["place"], G["circle"], G["rrect"], G["add"], G["mul"]
ex, up_t, n_f, B, padF = G["ex"], G["up_t"], G["n_f"], G["B"], G["padF"]
WX, PX, FY, bt = G["WX"], G["PX"], G["FY"], G["bt"]

def set_P(**over):
    Q = dict(P0); Q.update(over); G["P"].clear(); G["P"].update(Q)

def flat_pad_face(v, color):
    v.poly(place(circle(P0["pad_d"]/2 - P0["fillet_r"]), add(padF, mul(n_f, 0.05)), ex, up_t), color)

def model(v, upto, hi=None):
    """Draw the model as it is after step `upto`. Feature `hi` in orange."""
    def part(name, fn, *a, **kw):
        (acc if name == hi else (lambda f, *x, **y: f(*x, **y)))(fn, *a, **kw)
    over = {}
    if upto < 13: over["chin_d"] = 0.01; over["chin_t"] = 0.01
    if upto < 7: over.update(stem_w=P0["stem_w_foot"], foot_blend_r=0.01, stem_r=0.5)
    if upto < 11: over.update(soft_r=0.4, foot_blend_r=over.get("foot_blend_r", 0.01) if upto < 7 else 0.6, stem_r=0.6)
    set_P(**over)
    G["WELL"] = G["BODY_TOP"] if upto < 5 else "#141417"
    if hi == "well":
        G["WELL"] = ACC_HEX
    G["draw_shadow"](v, 0, 0)
    part("base", G["draw_base"], v)
    from_back = v.d[1] < -0.01
    def phone_group():
        if upto >= 6: part("stem", G["draw_stem"], v)
        if upto >= 8: part("hub", G["draw_hub"], v)
        if upto >= 9:
            part("pad", G["draw_pad"], v)
            if G["dot"](v.d, n_f) < 0:
                if upto < 10:
                    flat_pad_face(v, ACC["BODY_TOP"] if hi == "pad" else GREY["STEM"])
                else:
                    v.poly(place(circle(P0["puck_pocket_d"]/2), add(padF, mul(n_f, 0.06)), ex, up_t), ACC_HEX if hi == "pocket" else "#3A3A3E")
        if upto >= 22: part("phone", G["draw_phone"], v, True)
    def back_group():
        if upto >= 22: part("watch", G["draw_watch"], v)
        if upto >= 3: part("post", G["draw_post"], v)
        if upto >= 4: part("cradle", G["draw_cradle"], v, pods=(upto >= 22))
    def front_group():
        if upto >= 3: part("post", G["draw_post"], v)
        if upto >= 22: part("watch", G["draw_watch"], v)
        if upto >= 4: part("cradle", G["draw_cradle"], v, pods=(upto >= 22))
    if from_back:
        back_group(); phone_group()
    else:
        if v.d[1] > 0.99:          # straight front: phone group behind
            phone_group(); front_group()
        else:
            phone_group(); front_group()
    if 12 <= upto < 22:
        fy = G["flat_y"]
        if G["dot"](v.d, (0, -1, 0)) < 0:
            v.poly(place(circle(P0["watch_pocket_d"]/2), (WX, fy - 0.2, P0["watch_z"]), (1, 0, 0), (0, 0, 1)), ACC_HEX if hi == "wpocket" else "#3A3A3E")
    if hi == "chin":
        cz, cw = P0["chin_z"], P0["chin_w"]; fy = G["flat_y"]
        b = [(WX - cw/2, fy, cz - P0["chin_t"]), (WX + cw/2, fy, cz - P0["chin_t"]), (WX + cw/2, fy - P0["chin_d"], cz - P0["chin_t"]), (WX - cw/2, fy - P0["chin_d"], cz - P0["chin_t"])]
        t = [(x, y, cz) for x, y, _ in b]
        paint(ACC); v.solid(b, t, G["BODY_SH"], G["BODY_TOP"]); paint(GREY)
    if upto >= 14 and G["dot"](v.d, (0, 1, 0)) < 0:      # seen from behind: watch hole + groove
        yb = FY + P0["post_d"]/2 + 0.3
        g, hw, ht, hz = P0["cable_g"], P0["plug_hole_w"], P0["plug_hole_t"], P0["w_hole_z"]
        col = ACC_HEX if hi == "wcable" else "#3A3A3E"
        v.poly([(WX - hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz - ht/2), (WX + hw/2, yb, hz + ht/2), (WX - hw/2, yb, hz + ht/2)], col)
        v.poly([(WX - g/2, yb, bt), (WX + g/2, yb, bt), (WX + g/2, yb, hz - ht/2), (WX - g/2, yb, hz - ht/2)], col)
    if upto >= 15 and G["dot"](v.d, n_f) > 0:             # seen from behind: MagSafe hole + stem groove
        col = ACC_HEX if hi == "mcable" else "#3A3A3E"
        back = mul(n_f, -P0["stem_t"] - 0.3)
        hc = add(add(B, back), mul(up_t, -P0["mag_hole_r"]))
        v.poly(place(rrect(P0["plug_hole_w"], P0["plug_hole_t"], 0.5), hc, ex, up_t), col)
        tc = P0["stem_t"] / math.cos(math_T)
        a0 = (0, P0["stem_y"] + tc + 0.3, bt)
        a1 = add(hc, mul(up_t, -P0["plug_hole_t"]/2))
        g = P0["cable_g"]/2
        v.poly([add(a0, (-g, 0, 0)), add(a0, (g, 0, 0)), add(a1, (g, 0, 0)), add(a1, (-g, 0, 0))], col)
    set_P()

# ---------- 2D inset helpers (drawing classes from make_drawings) ----------
class Inset:
    def __init__(self, w, h):
        self.sh = D["Sheet"](0, 0, "", ""); self.w, self.h = w, h
    def view(self, ox, oy, s):
        return self.sh.view(ox, oy, s)
    def svg(self):
        body = "".join(self.sh.o).replace('font-size="3.0"', 'font-size="5.2"').replace('font-size="3.8"', 'font-size="5.5"')
        body = body.replace('stroke-width="0.18"', 'stroke-width="0.3"')
        return body, self.w, self.h

def fill_acc(v, pts, closed=True):
    v.path(pts, closed, 0.5, None, "#FFE0B0")

paint(GREY)

# ---------- page composer ----------
W, H = 1600, 1131

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def chip(x, y, w, label, detail, kind):
    h = 46
    if kind == "do":
        bg, fg, bd = "#FFFFFF", INK, "#D6D3CE"
    else:
        bg, fg, bd = "#FFF4E3", ACC_DARK, "#F5C27A"
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{bg}" stroke="{bd}" stroke-width="2"/>']
    if kind == "do":
        out.append(f'<text x="{x+16}" y="{y+30}" font-size="19" font-weight="700" fill="{fg}" font-family="Arial">{esc(label)}</text>')
        out.append(f'<text x="{x+w-14}" y="{y+30}" font-size="17" fill="{MUTED}" text-anchor="end" font-family="Arial">{esc(detail)}</text>')
    else:
        out.append(f'<text x="{x+16}" y="{y+30}" font-size="19" font-weight="700" fill="{fg}" font-family="Consolas, monospace">{esc(label)}</text>')
        out.append(f'<text x="{x+w-14}" y="{y+30}" font-size="19" fill="{INK}" text-anchor="end" font-family="Arial">{esc(detail)}</text>')
    return "".join(out), h + 10

def page(num, title, stage, view_svg=None, do=(), typ=(), inset=None, inset_title="SKETCH", note=None, check=None, big_inset=False):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
         f'<rect x="0" y="0" width="{W}" height="12" fill="{ACC_HEX}"/>']
    o.append(f'<circle cx="96" cy="100" r="62" fill="{INK}"/>')
    o.append(f'<text x="96" y="{100 + (24 if len(str(num)) < 3 else 18)}" font-size="{72 if len(str(num)) < 3 else 50}" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{num}</text>')
    o.append(f'<text x="182" y="92" font-size="40" font-weight="700" fill="{INK}" font-family="Arial">{esc(title)}</text>')
    o.append(f'<text x="184" y="130" font-size="21" fill="{MUTED}" font-family="Arial">{esc(stage)}</text>')
    if view_svg:
        vw, vh, body = view_svg
        x0, y0, aw, ah = (30, 160, 980, 560) if inset else (30, 170, 980, 920)
        o.append(f'<svg x="{x0}" y="{y0}" width="{aw}" height="{ah}" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid meet">{body}</svg>')
    cx, cy, cw = 1040, 175, 520
    if do:
        o.append(f'<text x="{cx}" y="{cy}" font-size="18" font-weight="700" fill="{MUTED}" letter-spacing="2" font-family="Arial">DO</text>'); cy += 14
        for label, det in do:
            s, h = chip(cx, cy, cw, label, det, "do"); o.append(s); cy += h
        cy += 16
    if typ:
        o.append(f'<text x="{cx}" y="{cy}" font-size="18" font-weight="700" fill="{MUTED}" letter-spacing="2" font-family="Arial">TYPE (names, not numbers)</text>'); cy += 14
        for label, det in typ:
            s, h = chip(cx, cy, cw, label, det, "type"); o.append(s); cy += h
        cy += 10
    if inset:
        body, iw, ih = inset
        ix, iy, iw_px, ih_px = (40, 730, 960, 330) if view_svg else (40, 175, 960, 880)
        o.append(f'<rect x="{ix}" y="{iy}" width="{iw_px}" height="{ih_px + 34}" rx="12" fill="#F7F6F3" stroke="#D6D3CE" stroke-width="2"/>')
        o.append(f'<text x="{ix + 14}" y="{iy + 24}" font-size="16" font-weight="700" fill="{MUTED}" letter-spacing="2" font-family="Arial">{inset_title}</text>')
        o.append(f'<svg x="{ix + 8}" y="{iy + 30}" width="{iw_px - 16}" height="{ih_px}" viewBox="0 0 {iw} {ih}" preserveAspectRatio="xMidYMid meet">{body}</svg>')
    if check:
        o.append(f'<rect x="{cx}" y="{1040}" width="{cw}" height="58" rx="10" fill="#E9F6EC" stroke="#8CC79A" stroke-width="2"/>')
        o.append(f'<text x="{cx + 16}" y="{1076}" font-size="18" fill="#1F6B33" font-family="Arial"><tspan font-weight="700">CHECK  </tspan>{esc(check)}</text>')
    if note:
        o.append(f'<text x="{cx}" y="{1020 if check else 1090}" font-size="17" fill="{MUTED}" font-family="Arial">{esc(note)}</text>')
    o.append(f'<text x="{W - 40}" y="{H - 14}" font-size="14" fill="{MUTED}" text-anchor="end" font-family="Arial">3-in-1 dock build booklet</text>')
    o.append("</svg>")
    return "".join(o)

def v3d(upto, hi, cam="hero", k=3.0, center=(0, 0, 60)):
    v = make_view(cam, k, center)
    model(v, upto, hi)
    s = v.svg(v.W, v.H)
    s = s.replace("{{clock}}", "#FF8A3D")
    return (v.W, v.H, inner(s))

def f(x, nd=2):
    return D["f"](x, nd)

# ---------- insets ----------
def ins_pill():
    I = Inset(150, 90); v = I.view(75, 45, 0.6)
    bl, bw = P0["base_l"], P0["base_w"]
    fill_acc(v, D["pill_pts"](bl, bw))
    v.cl((-bl/2 + bw/2, 0), (bl/2 - bw/2, 0)); v.cl((0, -bw/2 - 6), (0, bw/2 + 6))
    v.dim((-bl/2 + bw/2, 0), (bl/2 - bw/2, 0), 6, "base_l - base_w", True)
    v.leader((bl/2 - 15, -bw/2 + 15), (6, 10), "base_r")
    v.leader((0, 0), (-10, 14), "midpoint = origin", "end")
    return I.svg()

def ins_circle_top(cx, cy, d, dname, xname, yname, rect_wh=None, inner_rect=None, label=None):
    I = Inset(150, 100); v = I.view(75, 40, 0.55)
    bl, bw = P0["base_l"], P0["base_w"]
    v.vis(D["pill_pts"](bl, bw), fill="#FFFFFF")
    if rect_wh:
        pts = D["round_poly"](D["rect"](cx, cy, *rect_wh), 2*P0["wall"])
        fill_acc(v, pts)
        if inner_rect:
            v.path(D["rect"](cx, cy, *inner_rect[0]), True, 0.5, None, "#F7A83A")
    else:
        fill_acc(v, D["circle_pts"](cx, cy, d/2))
    v.cl((-bl/2 - 4, 0), (bl/2 + 4, 0)); v.cl((0, -bw/2 - 4), (0, bw/2 + 4))
    v.dim((0, bw/2), (cx, bw/2), 5, xname, True)
    v.dim((bl/2 if cx > 0 else -bl/2, 0), (bl/2 if cx > 0 else -bl/2, cy), 5 if cx > 0 else -5, yname, False)
    if rect_wh:
        v.dim((cx - rect_wh[0]/2, cy - rect_wh[1]/2), (cx + rect_wh[0]/2, cy - rect_wh[1]/2), -6, dname[0], True)
        v.leader((cx + rect_wh[0]/2, cy), (8, 10), dname[1])
    else:
        v.leader((cx + d/2*0.7, cy - d/2*0.7), (8, -18 if cy < 0 else 10), dname)
    return I.svg()

def ins_stem_profile():
    I = Inset(120, 150); v = I.view(30, 140, 0.95)
    T = math_T; tc = P0["stem_t"] / math.cos(T)
    A = (P0["stem_y"], P0["base_t"]); Bp = (P0["pad_y"], P0["pad_z"])
    nf = (-math.cos(T), math.sin(T))
    Bk = (Bp[0] - P0["stem_t"] * nf[0], Bp[1] - P0["stem_t"] * nf[1]); Dp = (P0["stem_y"] + tc, P0["base_t"])
    v.vis([(-10, P0["base_t"]), (70, P0["base_t"])], closed=False)
    fill_acc(v, [A, Bp, Bk, Dp])
    v.cl(A, (A[0], A[1] + 70))
    v.angle(A, math.pi/2 - T, math.pi/2, 30, "pad_tilt")
    v.dim(A, Bp, -8, "stem_len")
    v.dim(Bk, Dp, -6, "")
    v.leader(((Bk[0] + Dp[0]) / 2 + 3, (Bk[1] + Dp[1]) / 2), (12, 0), "stem_t")
    v.dim((0, P0["base_t"]), A, -10, "stem_y", True)
    v.leader(Bp, (-26, -6), "B = pad centre", "end")
    return I.svg()

def ins_taper():
    I = Inset(120, 150); v = I.view(60, 140, 0.95)
    zc, b = P0["pad_z"], P0["base_t"]
    v.vis([(-40, b), (40, b)], closed=False)
    v.vis([(-P0["stem_w_foot"]/2, b), (-P0["stem_w"]/2, zc), (P0["stem_w"]/2, zc), (P0["stem_w_foot"]/2, b)], fill="#FFFFFF")
    for sgn in (1, -1):
        fill_acc(v, [(sgn * P0["stem_w"]/2, zc), (sgn * P0["stem_w_foot"]/2, b), (sgn * (P0["stem_w_foot"]/2 + 4), b), (sgn * (P0["stem_w_foot"]/2 + 4), zc + 0)])
    v.cl((0, b - 4), (0, zc + 8))
    v.dim((-P0["stem_w"]/2, zc), (P0["stem_w"]/2, zc), 6, "stem_w", True)
    v.dim((-P0["stem_w_foot"]/2, b), (P0["stem_w_foot"]/2, b), -8, "stem_w_foot", True)
    v.leader((P0["stem_w_foot"]/2 + 2, b + 50), (10, 0), "mirror both sides")
    return I.svg()

def ins_circles(d_outer_name, d_inner_name, hi_outer):
    I = Inset(120, 110); v = I.view(60, 55, 1.2)
    ro, ri = P0["pad_d"]/2, P0["hub_d"]/2
    v.vis([(-P0["stem_w"]/2, -45), (-P0["stem_w"]/2, 0), (P0["stem_w"]/2, 0), (P0["stem_w"]/2, -45)], closed=False)
    if hi_outer:
        fill_acc(v, D["circle_pts"](0, 0, ro)); v.vis(D["circle_pts"](0, 0, ri), fill="none")
    else:
        v.vis(D["circle_pts"](0, 0, ro), fill="none"); fill_acc(v, D["circle_pts"](0, 0, ri))
    v.cl((-ro - 4, 0), (ro + 4, 0)); v.cl((0, -ro - 4), (0, ro + 4))
    v.dim((-ro, 0), (ro, 0), ro + 6, d_outer_name, True)
    v.dim((-ri, 0), (ri, 0), -ri - 6, d_inner_name, True)
    v.leader((0, 0), (16, 22), "centre = midpoint of stem top edge")
    return I.svg()

def ins_pocket(dname, dval_r, dpname):
    I = Inset(120, 100); v = I.view(60, 50, 1.2)
    v.vis(D["circle_pts"](0, 0, P0["pad_d"]/2), fill="#FFFFFF")
    fill_acc(v, D["circle_pts"](0, 0, dval_r))
    v.dim((-dval_r, 0), (dval_r, 0), dval_r + 4, dname, True)
    v.leader((0, -dval_r * 0.5), (14, 16), f"cut {dpname}")
    v.leader((P0["pad_d"]/2 * 0.7, P0["pad_d"]/2 * 0.7), (12, -6), "concentric")
    return I.svg()

def ins_watch(hi):
    I = Inset(110, 110); v = I.view(55, 100, 1.3)
    r = P0["post_d"]/2; b = P0["base_t"]; zt = P0["post_h"]; zw = P0["watch_z"]; pr = P0["watch_pocket_d"]/2
    yo = 0
    v.vis([(-r, b), (-r, zt), (r, zt), (r, b)], closed=False)
    v.vis([(-30, b), (30, b)], closed=False)
    xw = 0
    if hi == "wpocket":
        fill_acc(v, D["circle_pts"](0, zw, pr))
        v.dim((-pr, zw), (pr, zw), pr + 4, "watch_pocket_d", True)
        v.dim((r, b - b), (r, zw), 10, "watch_z", False)
    else:
        v.vis(D["circle_pts"](0, zw, pr), fill="none")
        fill_acc(v, D["rect"](0, P0["chin_z"] - P0["chin_t"]/2, P0["chin_w"], P0["chin_t"]))
        v.dim((-P0["chin_w"]/2, P0["chin_z"] - P0["chin_t"]), (P0["chin_w"]/2, P0["chin_z"] - P0["chin_t"]), -5, "chin_w", True)
        v.dim((r, b - b), (r, P0["chin_z"]), 10, "chin_z", False)
        v.leader((P0["chin_w"]/2, P0["chin_z"] - P0["chin_t"]/2), (12, 6), "chin_t")
    v.cl((0, b - 4), (0, zt + 6))
    return I.svg()

def under(hi):
    """Underside (viewed from below), cumulative to feature `hi`."""
    order = ["plate", "bend", "holes", "chan", "feet"]
    n = order.index(hi)
    I = Inset(240, 150); v = I.view(120, 80, 0.95)
    bl, bw, ch = P0["base_l"], P0["base_w"], P0["base_chamfer"]
    m = lambda pts: [(-x, y) for x, y in pts]
    v.vis(D["pill_pts"](bl, bw), fill="#FFFFFF"); v.vis(D["pill_pts"](bl - 2*ch, bw - 2*ch), fill="none")
    def shape(name, pts):
        if order.index(name) > n: return
        if name == hi: fill_acc(v, pts)
        else: v.path(pts, True, 0.5, None, "#D9D6D1")
    cw, cy = P0["cable_w"], P0["chan_y"]
    shape("plate", m(D["rect"](0, P0["plate_y"], P0["plate_l"] + 1, P0["plate_w"] + 1)))
    shape("bend", m(D["rect"](PX, (FY - P0["plug_hole_t"]/2 + FY + P0["bend_r"]) / 2, cw, P0["plug_hole_t"]/2 + P0["bend_r"])))
    chan = [(WX - cw/2, P0["w_hole_y"]), (WX - cw/2, cy + cw/2), (PX + cw/2, cy + cw/2), (PX + cw/2, FY - cw/2),
            (PX - cw/2, FY - cw/2), (PX - cw/2, cy - cw/2), (P0["exit_w"]/2, cy - cw/2), (P0["exit_w"]/2, bw/2),
            (-P0["exit_w"]/2, bw/2), (-P0["exit_w"]/2, cy - cw/2), (WX + cw/2, cy - cw/2), (WX + cw/2, P0["w_hole_y"])]
    shape("chan", m(chan))
    shape("holes", m(D["rect"](WX, P0["w_hole_y"], P0["plug_hole_t"], P0["plug_hole_w"])))
    shape("holes", m(D["rect"](0, P0["s_hole_y"], P0["plug_hole_t"], P0["plug_hole_w"])))
    v.vis(m(D["rect"](PX, FY, P0["plug_hole_w"], P0["plug_hole_t"])), fill="#555")
    for sx in (-1, 1):
        for sy in (-1, 1):
            shape("feet", D["circle_pts"](sx * P0["foot_x"], sy * P0["foot_y"], P0["foot_d"]/2))
    v.cl((-bl/2 - 4, 0), (bl/2 + 4, 0)); v.cl((0, -bw/2 - 4), (0, bw/2 + 4))
    if hi == "plate":
        v.dim((-(P0["plate_l"]/2 + .5), -bw/2), ((P0["plate_l"]/2 + .5), -bw/2), -6, "plate_l + 2*clearance", True)
        v.dim((bl/2, 0), (bl/2, P0["plate_y"]), 5, "-plate_y", False)
        v.leader((-20, P0["plate_y"]), (-40, -20), "plate_w + 2*clearance", "end")
    if hi == "bend":
        v.leader((-PX, FY + 4), (-30, -28), "cable_w wide, up relief_h", "end")
        v.dim((bl/2, 0), (bl/2, FY + P0["bend_r"]), 5, "-front_y - bend_r", False)
    if hi == "holes":
        v.leader((-WX, P0["w_hole_y"] + 6), (30, 26), "plug_hole_t x plug_hole_w")
        v.dim((bl/2, 0), (bl/2, P0["s_hole_y"]), 5, "s_hole_y", False)
        v.dim((-bl/2, 0), (-bl/2, P0["w_hole_y"]), -5, "w_hole_y", False)
    if hi == "chan":
        v.dim((bl/2, 0), (bl/2, cy), 5, "chan_y", False)
        v.dim((-P0["exit_w"]/2, bw/2), (P0["exit_w"]/2, bw/2), 5, "exit_w", True)
        v.leader((-PX + cw/2, 0), (30, -24), "slots cable_w")
    if hi == "feet":
        v.dim((0, -bw/2), (P0["foot_x"], -bw/2), -6, "foot_x", True)
        v.dim((bl/2, 0), (bl/2, P0["foot_y"]), 5, "foot_y", False)
        v.leader((P0["foot_x"] + 3.5, P0["foot_y"] + 3.5), (14, -10), "foot_d")
    v.label(0, -bw/2 - 18, "VIEWED FROM BELOW")
    return I.svg()

# ---------- pages ----------
pages = []
S1, S2, S3, S4 = "Stage 1 · Main body", "Stage 2 · Watch pocket and cable paths", "Stage 3 · Underside", "Stage 4 · Finish"

def cover():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="0" y="0" width="{W}" height="12" fill="{ACC_HEX}"/>',
         f'<text x="60" y="120" font-size="64" font-weight="700" fill="{INK}" font-family="Arial">3-in-1 Charging Dock</text>',
         f'<text x="62" y="168" font-size="28" fill="{MUTED}" font-family="Arial">CAD build booklet for Autodesk Fusion · 23 steps</text>']
    vw, vh, body = v3d(22, None, "hero", 3.0, (0, 0, 70))
    o.append(f'<svg x="20" y="200" width="1000" height="880" viewBox="0 0 {vw} {vh}">{body}</svg>')
    lx, ly = 1060, 230
    o.append(f'<text x="{lx}" y="{ly}" font-size="22" font-weight="700" fill="{INK}" font-family="Arial">How to read each page</text>')
    rows = [("big number", "the step"),
            ("grey", "what you already made"),
            ("orange", "what you make in this step"),
            ("DO chips", "the Fusion actions, in order"),
            ("orange chips", "type these NAMES, not numbers"),
            ("SKETCH box", "where each name goes"),
            ("green CHECK", "the value Fusion must show")]
    for i, (a, b) in enumerate(rows):
        y = ly + 40 + i * 44
        col = ACC_HEX if a.startswith("orange") else ("#8CC79A" if "green" in a else ("#B8B4AD" if a == "grey" else INK))
        o.append(f'<rect x="{lx}" y="{y - 20}" width="26" height="26" rx="6" fill="{col}"/>')
        o.append(f'<text x="{lx + 40}" y="{y}" font-size="20" font-weight="700" fill="{INK}" font-family="Arial">{a}</text>')
        o.append(f'<text x="{lx + 200}" y="{y}" font-size="20" fill="{MUTED}" font-family="Arial">{b}</text>')
    y = ly + 40 + len(rows) * 44 + 40
    o.append(f'<text x="{lx}" y="{y}" font-size="22" font-weight="700" fill="{INK}" font-family="Arial">You need</text>')
    for i, t in enumerate(["Fusion, new design, Z up, mm", "PhoneStandParameters script run once", "  (message: Added 100 ... All derived values match)",
                           "dock-drawings.pdf open beside you", "Ctrl+S after every page"]):
        o.append(f'<text x="{lx}" y="{y + 38 + i * 34}" font-size="19" fill="{INK}" font-family="Arial">{esc(t)}</text>')
    o.append("</svg>")
    return "".join(o)

pages.append(cover())

pages.append(page(1, "Pill outline", S1,
    view_svg=None,
    do=[("Create Sketch", "XY plane"), ("Slot > Center to Center", "(-60,0) to (60,0)"), ("Horizontal/Vertical", "centre line"),
        ("Midpoint", "centre line + origin"), ("D (dimension)", "centre line, end arc"), ("Finish Sketch", "name: Base outline")],
    typ=[("base_l - base_w", "120"), ("base_r", "R50")],
    inset=ins_pill(), check="all lines black, 220 long overall", big_inset=True))
# a 3D page needs a view; make page 1 show the flat outline in 3D too
v = make_view("hero", 3.0, (0, 0, 30))
paint(ACC); v.poly(place(G["pill"](P0["base_l"], P0["base_w"]), (0, 0, 0), (1, 0, 0), (0, 1, 0)), "#FFE0B0", ACC_HEX, 3); paint(GREY)
pages[-1] = page(1, "Pill outline", S1, view_svg=(v.W, v.H, inner(v.svg(v.W, v.H))),
    do=[("Create Sketch", "XY plane"), ("Slot > Center to Center", "(-60,0) to (60,0)"), ("Horizontal/Vertical", "centre line"),
        ("Midpoint", "centre line + origin"), ("D (dimension)", "centre line, end arc"), ("Finish Sketch", "name: Base outline")],
    typ=[("base_l - base_w", "120"), ("base_r", "R50")], inset=ins_pill(), check="all lines black, 220 long overall")

pages.append(page(2, "Base slab", S1, v3d(2, "base", k=3.0, center=(0, 0, 25)),
    do=[("Extrude (E)", "click inside pill"), ("Direction", "One Side, up"), ("Operation", "New Body"), ("Rename body", "Dock"),
        ("Chamfer", "bottom edge loop")],
    typ=[("base_t", "22"), ("base_chamfer", "3")],
    check="top face area 19853.982 mm²"))

pages.append(page(3, "Watch post", S1, v3d(3, "post", k=3.0, center=(0, 0, 35)),
    do=[("Create Sketch", "base top face"), ("Center Diameter Circle", "left, front"), ("D", "circle, origin to centre x2"),
        ("Extrude", "Join"), ("Fillet", "top edge")],
    typ=[("post_d", "35.5"), ("pods_x", "55 (left)"), ("-front_y", "15 (front)"), ("post_h - base_t", "55.75 (extrude box)"), ("3 * fillet_r", "6 (fillet box)")],
    inset=ins_circle_top(WX, FY, P0["post_d"], "post_d", "pods_x", "-front_y"), check="post top 77.75 above XY"))

pages.append(page(4, "AirPods cradle", S1, v3d(4, "cradle", k=3.0, center=(0, 0, 35)),
    do=[("Create Sketch", "base top face"), ("Center Rectangle", "right, front"), ("D", "2 edges, centre x2"),
        ("Extrude", "Join"), ("Fillet", "4 vertical corners")],
    typ=[("cradle_l", "69.6"), ("cradle_t", "30.7"), ("pods_top_z - base_t", "23.1 (extrude box)"), ("2 * wall", "8 (fillet box)")],
    inset=ins_circle_top(PX, FY, 0, ("cradle_l", "cradle_t"), "pods_x", "-front_y", rect_wh=(P0["cradle_l"], P0["cradle_t"]))))

pages.append(page(5, "Well and plug shaft", S1, v3d(5, "well", k=4.2, center=(45, -15, 35)),
    do=[("Sketch on cradle top", "Center Rectangle"), ("Extrude", "Cut, down"), ("Fillet", "4 well corners"),
        ("Sketch on well floor", "small Center Rectangle"), ("Extrude", "Cut, All, down")],
    typ=[("well_l", "61.6"), ("well_t", "22.7"), ("-pods_well_d", "-15 (extrude box)"), ("2 * wall", "8 (fillet box)"), ("plug_hole_w", "12.65"), ("plug_hole_t", "6.8")],
    inset=ins_circle_top(PX, FY, 0, ("well_l", "well_t"), "pods_x", "-front_y", rect_wh=(P0["well_l"], P0["well_t"]),
                         inner_rect=[(P0["plug_hole_w"], P0["plug_hole_t"])]),
    check="well floor 30.1 above XY"))

pages.append(page(6, "Stem", S1, v3d(6, "stem", k=3.0, center=(0, 0, 60)),
    do=[("Create Sketch", "YZ plane, view RIGHT"), ("Project/Include > Intersect", "Dock body"), ("Line x4", "A B C D, closed"),
        ("Parallel / Perpendicular", "AB∥DC, BC⊥AB"), ("Extrude", "Symmetric, Whole Length, Join")],
    typ=[("pad_tilt", "15°"), ("stem_len", "108.5"), ("stem_t", "12"), ("stem_y", "10"), ("stem_w_foot", "32")],
    inset=ins_stem_profile(), check="point B: 126.805 up, 38.082 back"))

pages.append(page(7, "Taper the stem", S1, v3d(7, "stem", "front", 4.0, (0, 0, 75)),
    do=[("Create Sketch", "XZ plane, view FRONT"), ("Line x4", "thin sliver, right side"), ("Mirror", "about centre line"),
        ("Extrude", "both slivers, Symmetric, All, Cut")],
    typ=[("stem_w / 2", "11"), ("stem_w_foot / 2", "16"), ("base_t", "22"), ("pad_z", "126.805")],
    inset=ins_taper(), check="32 wide at base, 22 at top"))

pages.append(page(8, "Hub", S1, v3d(8, "hub", "rear34", 4.2, (0, 30, 100)),
    do=[("Create Sketch", "stem front face"), ("Project", "top edge of that face"), ("2 circles", "same centre"),
        ("Midpoint", "centre + top edge"), ("Extrude small circle", "backward, Join")],
    typ=[("hub_d", "38.04"), ("pad_d", "63.4 (draw now, use next)"), ("hub_t", "12")],
    inset=ins_circles("pad_d", "hub_d", False)))

pages.append(page(9, "Pad", S1, v3d(9, "pad", "hero", 4.2, (0, 30, 110)),
    do=[("Show sketch", "Hub and pad"), ("Extrude", "all regions in big circle"), ("Direction", "forward, Join"), ("Hide sketch", "")],
    typ=[("pad_t", "7.5")],
    inset=ins_circles("pad_d", "hub_d", True)))

pages.append(page(10, "Puck pocket", S1, v3d(10, "pocket", "front", 5.0, (0, 0, 125)),
    do=[("Create Sketch", "pad front face"), ("Circle", "near centre"), ("Concentric", "with pad edge"), ("Extrude", "Cut, into pad")],
    typ=[("puck_pocket_d", "55.7"), ("-puck_t", "-4.5")],
    inset=ins_pocket("puck_pocket_d", P0["puck_pocket_d"]/2, "-puck_t"), check="pocket floor to pad back 3.000"))

pages.append(page(11, "Soft edges", S1, v3d(11, None, "hero", 3.0, (0, 0, 70)),
    do=[("Fillet 1", "4 long stem edges"), ("Fillet 2", "stem to base loop"), ("Fillet 3", "hub back edge"), ("Fillet 4", "pad 2 rims"),
        ("Fillet 5, 6", "post and cradle to base"), ("Fillet 7, 8", "cradle top, base top")],
    typ=[("stem_r", "4"), ("foot_blend_r", "8"), ("soft_r", "3"), ("fillet_r", "2")],
    note="One Fillet feature per row. If one fails, do its edges one at a time and tell me which edge."))

pages.append(page(12, "Watch pocket", S2, v3d(12, "wpocket", "front", 6.0, (WX, 0, 55)),
    do=[("Offset Plane", "from XZ"), ("Create Sketch", "on that plane"), ("Circle", "over the post"),
        ("Extrude", "Two Sides, Cut"), ("Side 1", "back"), ("Side 2", "All, forward")],
    typ=[("watch_face_y", "-31.25"), ("watch_pocket_d", "27.8"), ("watch_z", "60"), ("watch_t", "7")],
    inset=ins_watch("wpocket"), inset_title="SKETCH (FRONT)"))

pages.append(page(13, "Chin rest", S2, v3d(13, "chin", "hero", 6.0, (WX, -20, 50)),
    do=[("Create Sketch", "Watch face plane"), ("Center Rectangle", "under the pocket"), ("Extrude", "Two Sides, Join"),
        ("Side 1 / Side 2", "forward / back"), ("Fillet", "front edges")],
    typ=[("chin_w", "22"), ("chin_t", "4"), ("chin_z", "40.5 (top edge)"), ("chin_d", "8 forward"), ("wall", "4 back"), ("fillet_r", "2")],
    inset=ins_watch("chin"), inset_title="SKETCH (FRONT)"))

pages.append(page(14, "Watch cable path", S2, v3d(14, "wcable", "rear34", 5.5, (WX, 0, 50)),
    do=[("Offset Plane", "from YZ, through post"), ("Sketch + Intersect", "view RIGHT"), ("Rectangle", "pocket floor to past back"),
        ("Extrude", "Symmetric, Cut"), ("Rectangle", "groove on post back"), ("Extrude", "Symmetric, Cut")],
    typ=[("watch_x", "-55"), ("plug_hole_t", "6.8"), ("w_hole_z", "49.5"), ("plug_hole_w", "12.65"), ("cable_g", "5.1")],
    note="Hole fits a USB-C plug. Groove is open at the back: the cable presses in."))

pages.append(page(15, "MagSafe cable path", S2, v3d(15, "mcable", "rear34", 4.2, (0, 30, 80)),
    do=[("Sketch on YZ", "Intersect body, view RIGHT"), ("Point", "midpoint of pocket floor"), ("4 lines", "hole through pad + stem"),
        ("Extrude", "Symmetric, Cut"), ("4 lines", "groove strip on stem back"), ("Extrude", "Symmetric, Cut")],
    typ=[("mag_hole_r ± plug_hole_t / 2", "21.05 / 27.85"), ("pad_skin + stem_t + 1", "16"), ("plug_hole_w", "12.65"), ("cable_g", "5.1")]))

pages.append(page(16, "Steel plate pocket", S3, None,
    do=[("View BOTTOM", ""), ("Create Sketch", "base bottom face"), ("Centre line", "construction, along Y"), ("Center Rectangle", "front half"),
        ("Extrude", "Cut, up")],
    typ=[("plate_l + 2 * clearance", "71"), ("plate_w + 2 * clearance", "35"), ("-plate_y", "25"), ("plate_t + clearance", "12.5 deep")],
    inset=under("plate"), inset_title="UNDERSIDE", big_inset=True, check="pocket floor to top face 9.500"))

pages.append(page(17, "Cable bend pocket", S3, None,
    do=[("Sketch", "bottom face"), ("Rectangle", "under plug shaft"), ("Extrude", "Cut, up")],
    typ=[("cable_w", "5.6"), ("pods_x", "55"), ("-front_y + plug_hole_t/2", "18.4"), ("-front_y - bend_r", "1.2"), ("relief_h", "16.1")],
    inset=under("bend"), inset_title="UNDERSIDE", big_inset=True))

pages.append(page(18, "Cable drop holes", S3, None,
    do=[("Sketch", "bottom face"), ("2 Center Rectangles", "watch + MagSafe"), ("Extrude", "Cut, All, up")],
    typ=[("plug_hole_t x plug_hole_w", "6.8 x 12.65"), ("w_hole_y", "9.075"), ("s_hole_y", "36.748")],
    inset=under("holes"), inset_title="UNDERSIDE", big_inset=True))

pages.append(page(19, "Channels and back exit", S3, None,
    do=[("Sketch", "bottom face"), ("3 Center to Center Slots", "A, B, C joined"), ("2-Point Rectangle", "exit, Symmetry"),
        ("Extrude", "all regions, Cut, up")],
    typ=[("cable_w", "5.6 wide + deep"), ("chan_y", "25"), ("exit_w", "15.8"), ("chan_y - cable_w / 2", "22.2")],
    inset=under("chan"), inset_title="UNDERSIDE", big_inset=True, check="back shows one 15.8 x 5.6 slot"))

pages.append(page(20, "Foot pockets", S3, None,
    do=[("Sketch", "bottom face"), ("Circle", "one corner"), ("Mirror x2", "4 circles"), ("Extrude", "Cut, up")],
    typ=[("foot_d", "10"), ("foot_x", "80"), ("foot_y", "30"), ("foot_pocket", "2")],
    inset=under("feet"), inset_title="UNDERSIDE", big_inset=True))

pages.append(page(21, "Steel plate body", S4, None,
    do=[("Sketch", "plate pocket floor"), ("Center Rectangle", "inside pocket"), ("Extrude", "down, New Body"), ("Rename", "Steel plate"),
        ("Physical Material", "Steel; Dock: PLA")],
    typ=[("plate_l", "70"), ("plate_w", "34"), ("clearance", "0.5 gap each side"), ("plate_t", "12")],
    inset=under("plate"), inset_title="UNDERSIDE (PLATE GOES IN THE POCKET)", big_inset=True, check="plate mass about 224 g"))

pages.append(page(22, "Stand-ins for renders", S4, v3d(22, None, "hero", 3.0, (0, 0, 70)),
    do=[("Folder", "Reference (not printed)"), ("Phone", "pad face, New Body"), ("MagSafe + watch puck", "pocket floors"),
        ("AirPods case", "well floor"), ("Appearance (A)", "matte body, anodized stem")],
    typ=[("phone_h x phone_w", "149.61 x 71.45"), ("phone_t", "8.25"), ("phone_corner_r", "12.8"), ("pods_w x pods_t x pods_h", "60.6 x 21.7 x 45.2")],
    note="Simple bodies from parameters. Never insert downloaded models."))

pages.append(page(23, "Render, drawing, export", S4, v3d(22, None, "rear34", 3.0, (0, 10, 70)),
    do=[("RENDER workspace", "Photo Booth, dark bg"), ("Named Views", "Hero, Front, Side, Rear"), ("Render", "1920 x 1080, Final"),
        ("New Drawing", "A3, ISO, 1:2"), ("Export PDF", "drawing"), ("Export", ".f3d + STL (Dock)")],
    typ=[],
    check="4 PNG, 1 PDF, .f3d, STL"))

for i, s in enumerate(pages):
    open(os.path.join(OUT, f"page{i:02d}.svg"), "w").write(s)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>']
html += pages
html.append("</body></html>")
open(os.path.join(OUT, "booklet.html"), "w").write("".join(html))
print("pages", len(pages))
