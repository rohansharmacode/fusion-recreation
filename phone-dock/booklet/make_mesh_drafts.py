import sys, os, math
path = "/home/user/fusion-recreation/phone-dock/booklet/make_booklet.py"
src = open(path).read(); src = src[:src.index("# ---------- pages ----------")]
OUT = sys.argv[1]; sys.argv = [path, OUT]
ns = {"__file__": path, "__name__": "x"}; exec(compile(src, path, "exec"), ns)
G, P, mv, inner, D = ns["G"], ns["P0"], ns["make_view"], ns["inner"], ns["D"]
add, mul, place, circle, rrect = ns["add"], ns["mul"], ns["place"], ns["circle"], ns["rrect"]
ex, up_t, n_f, B = ns["ex"], ns["up_t"], ns["n_f"], ns["B"]
WX, PX, FY, bt = ns["WX"], ns["PX"], ns["FY"], ns["bt"]
paint, GREY = ns["paint"], ns["GREY"]
T = math.radians(P["pad_tilt"])
ACC = "#F28C18"; HOLE = "#2B2B2F"; HOLE_LIP = "#5A5852"

def full(v, extra_after_stem=None, extra_after_all=None):
    paint(GREY); G["WELL"] = "#141417"
    G["draw_shadow"](v, 0, 0); G["draw_base"](v)
    G["draw_stem"](v); G["draw_hub"](v); G["draw_pad"](v)
    v.poly(place(circle(P["puck_pocket_d"]/2), add(G["padF"], mul(n_f, 0.06)), ex, up_t), "#3A3A3E")
    if extra_after_stem: extra_after_stem(v)
    G["draw_post"](v)
    fy = G["flat_y"]
    v.poly(place(circle(P["watch_pocket_d"]/2), (WX, fy - 0.2, P["watch_z"]), (1, 0, 0), (0, 0, 1)), "#3A3A3E")
    G["draw_cradle"](v, pods=False)
    if extra_after_all: extra_after_all(v)

def hexagon(c, a1, a2, r):
    return [add(c, add(mul(a1, r * math.cos(math.radians(30 + 60*i))), mul(a2, r * math.sin(math.radians(30 + 60*i))))) for i in range(6)]

# ---------- option 1: perforated bridge ----------
H0, H1, TH = bt, bt + 13, 6.0
def bez(t):
    p0, p1, p2 = (WX + 14, FY + 4), (-6, 12), (PX - 30, FY + 6)
    x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
    y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
    dx = 2*(1-t)*(p1[0]-p0[0]) + 2*t*(p2[0]-p1[0]); dy = 2*(1-t)*(p1[1]-p0[1]) + 2*t*(p2[1]-p1[1])
    L = math.hypot(dx, dy); return (x, y), (dx/L, dy/L, 0), (-dy/L, dx/L, 0)
def bridge(v):
    N = 40
    pts = [bez(i/N) for i in range(N+1)]
    front = [(p[0] + nrm[0]*(-TH/2), p[1] + nrm[1]*(-TH/2)) for p, tg, nrm in pts]
    back = [(p[0] + nrm[0]*(TH/2), p[1] + nrm[1]*(TH/2)) for p, tg, nrm in pts]
    # top cap
    v.poly([(x, y, H1) for x, y in front] + [(x, y, H1) for x, y in reversed(back)], "#ECEAE6")
    # front face as strips, lit by orientation
    for i in range(N):
        (x0, y0), (x1, y1) = front[i], front[i+1]
        quad = [(x0, y0, H0), (x1, y1, H0), (x1, y1, H1), (x0, y0, H1)]
        nx = pts[i][2][0]
        shade = 0.80 + 0.12 * (-nx)
        c = int(220 * shade); col = f"#{c:02x}{int(c*0.985):02x}{int(c*0.96):02x}"
        v.poly(quad, col, col, 0.6)
    # soft top round highlight
    v.poly([(x, y, H1 - 0.3) for x, y in front] + [(x, y, H1) for x, y in reversed(front)], "#F4F2EE")
    # hex holes on the front face
    for k in range(9):
        t = 0.08 + 0.84 * k / 8
        p, tg, nrm = bez(t)
        c = (p[0] + nrm[0]*(-TH/2 - 0.05), p[1] + nrm[1]*(-TH/2 - 0.05), (H0 + H1)/2 + 0.5)
        v.poly(hexagon(c, tg, (0, 0, 1), 4.6), HOLE_LIP)
        v.poly(hexagon(add(c, mul((nrm[0], nrm[1], 0), 1.2)), tg, (0, 0, 1), 3.9), HOLE)

# ---------- option 2: hex-cut stem ----------
def stem_hex(v):
    H = P["pad_z"] - bt
    for k in range(6):
        z = bt + 16 + k * 11.5
        if z > P["pad_z"] - P["pad_d"]/2 * math.cos(T) - 4: break
        hw = (P["stem_w_foot"] + (P["stem_w"] - P["stem_w_foot"]) * (z - bt) / H) / 2
        yf = P["stem_y"] + (z - bt) * math.tan(T)
        c = (hw + 0.2, yf + P["stem_t"] / math.cos(T) / 2, z)
        a2 = (0, math.sin(T), math.cos(T)); a1 = (0, math.cos(T), -math.sin(T))
        v.poly(hexagon(c, a1, a2, 4.4), HOLE_LIP)
        v.poly(hexagon(add(c, (0.3, 0, 0)), a1, a2, 3.6), HOLE)
        # through-hole glimpse on the front edge: none (holes run left-right)

# ---------- option 3: hex underside (2D, viewed from below) ----------
def underside_svg():
    I = ns["Inset"](240, 150); v = I.view(120, 78, 0.95)
    bl, bw, ch = P["base_l"], P["base_w"], P["base_chamfer"]
    m = lambda pts: [(-x, y) for x, y in pts]
    v.vis(D["pill_pts"](bl, bw), fill="#E4E1DC"); v.vis(D["pill_pts"](bl - 2*ch, bw - 2*ch), fill="#EEECE8")
    cw, cy = P["cable_w"], P["chan_y"]
    keep = []
    keep.append(("rect", 0, P["plate_y"], P["plate_l"]/2 + 4, P["plate_w"]/2 + 4))
    for (x, y, w, h) in [(WX, P["w_hole_y"], 7, 13), (0, P["s_hole_y"], 7, 13), (PX, FY, 13, 7)]:
        keep.append(("rect", x, y, w/2 + 4, h/2 + 4))
    segs = [((WX, P["w_hole_y"]), (WX, cy)), ((WX, cy), (PX, cy)), ((PX, cy), (PX, FY)), ((0, cy), (0, bw/2))]
    feet = [(sx * P["foot_x"], sy * P["foot_y"]) for sx in (-1, 1) for sy in (-1, 1)]
    def ok(x, y, r):
        # inside pill inset
        hx = bl/2 - bw/2
        dx = max(abs(x) - hx, 0)
        if math.hypot(dx, y) > bw/2 - ch - 5 - r: return False
        for _, cx, cyy, ax, ay in keep:
            if abs(x - cx) < ax + r and abs(y - cyy) < ay + r: return False
        for (a, b) in segs:
            (x0, y0), (x1, y1) = a, b
            L2 = (x1-x0)**2 + (y1-y0)**2
            t = max(0, min(1, ((x-x0)*(x1-x0) + (y-y0)*(y1-y0)) / L2)) if L2 else 0
            px, py = x0 + t*(x1-x0), y0 + t*(y1-y0)
            if math.hypot(x-px, y-py) < cw/2 + 2.5 + r: return False
        for fx, fy in feet:
            if math.hypot(x-fx, y-fy) < 5 + 3 + r: return False
        return True
    r, pitch = 3.6, 8.4
    row = 0; y = -bw/2
    while y < bw/2:
        off = (pitch/2) if row % 2 else 0
        x = -bl/2 + off
        while x < bl/2:
            if ok(x, y, r):
                hx = [(x + r*math.cos(math.radians(30+60*i)), y + r*math.sin(math.radians(30+60*i))) for i in range(6)]
                v.path(m(hx), True, 0.3, None, "#4A4844")
            x += pitch
        y += pitch * math.sqrt(3)/2; row += 1
    v.path(m(D["rect"](0, P["plate_y"], P["plate_l"] + 1, P["plate_w"] + 1)), True, 0.5, None, "#B9C3CF")
    chan = [(WX - cw/2, P["w_hole_y"]), (WX - cw/2, cy + cw/2), (PX + cw/2, cy + cw/2), (PX + cw/2, FY - cw/2),
            (PX - cw/2, FY - cw/2), (PX - cw/2, cy - cw/2), (P["exit_w"]/2, cy - cw/2), (P["exit_w"]/2, bw/2),
            (-P["exit_w"]/2, bw/2), (-P["exit_w"]/2, cy - cw/2), (WX + cw/2, cy - cw/2), (WX + cw/2, P["w_hole_y"])]
    v.path(m(chan), True, 0.4, None, "#F7C98A")
    for fx, fy in feet:
        v.path(D["circle_pts"](fx, fy, P["foot_d"]/2), True, 0.4, None, "#6B6862")
    v.label(0, -bw/2 - 14, "UNDERSIDE, VIEWED FROM BELOW")
    return I.svg()

W, H = 1800, 1250
def panel(x, y, w, h, svgbody, vw, vh, title, sub, pros):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#FAF9F7" stroke="#E2DFDA" stroke-width="2"/>',
         f'<text x="{x+24}" y="{y+44}" font-size="28" font-weight="700" fill="#1B1B1E" font-family="Arial">{title}</text>',
         f'<text x="{x+24}" y="{y+76}" font-size="18" fill="#6B6862" font-family="Arial">{sub}</text>',
         f'<svg x="{x+10}" y="{y+90}" width="{w-20}" height="{h-200}" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid meet">{svgbody}</svg>']
    for i, (sym, t) in enumerate(pros):
        col = "#1F7A3A" if sym == "+" else "#B3261E"
        o.append(f'<text x="{x+24}" y="{y+h-92+i*28}" font-size="18" fill="{col}" font-family="Arial"><tspan font-weight="700">{sym}  </tspan><tspan fill="#33322F">{t}</tspan></text>')
    return "".join(o)

v1 = mv("hero", 6.2, (-8, 0, 38), W=1000, H=760); full(v1, extra_after_stem=bridge)
v2 = mv("hero", 5.4, (5, 15, 70), W=1000, H=760); full(v2, extra_after_all=stem_hex)
u_body, uw, uh = underside_svg()
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="40" y="66" font-size="40" font-weight="700" fill="#1B1B1E" font-family="Arial">Mesh / hex options: draft looks</text>',
     '<text x="42" y="102" font-size="21" fill="#6B6862" font-family="Arial">Drafts from the real geometry. Hexagon cut-outs made with Polygon + Pattern + Cut, all sizes as parameters.</text>']
o.append(panel(30, 130, 870, 540, inner(v1.svg(v1.W, v1.H)), v1.W, v1.H, "1. Perforated bridge (recommended)",
               "Low curved web joins post, stem foot and cradle; 9 hex windows",
               [("+", "ties the 3 chargers into one object"), ("+", "no load on the holes; easy to print"), ("-", "adds a part to the clean pill top")]))
o.append(panel(910, 130, 860, 540, inner(v2.svg(v2.W, v2.H)), v2.W, v2.H, "2. Hex-cut stem",
               "Column of hex windows through the stem sides",
               [("+", "light, technical look on the hero part"), ("-", "stem holds the phone: holes weaken it"), ("-", "only 12 thick: small hexes, tight walls")]))
o.append(panel(30, 690, 1740, 530, u_body, uw, uh, "3. Hex underside",
               "Hex pockets in the free areas around the steel plate (blue), channels (orange) and feet",
               [("+", "hidden, strong, saves material; great section detail in the drawing"), ("-", "not visible when the dock is on a desk")]))
o.append("</svg>")
open(os.path.join(OUT, "mesh-options.svg"), "w").write("".join(o))
print("ok")
