"""Adaptive-base upgrade: target render + Lego-style pages U0 to U3.
Run: python3 make_upgrade.py <out_dir>
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "make_booklet.py")
src = open(path).read(); src = src[:src.index("# ---------- pages ----------")]
OUT = sys.argv[1]; sys.argv = [path, OUT]
ns = {"__file__": path, "__name__": "x"}; exec(compile(src, path, "exec"), ns)
G, P0, mv, inner, D, page = ns["G"], ns["P0"], ns["make_view"], ns["inner"], ns["D"], ns["page"]
add, mul, place, circle, rrect, dot = ns["add"], ns["mul"], ns["place"], ns["circle"], ns["rrect"], G["dot"]
ex, up_t, n_f, B, padF = ns["ex"], ns["up_t"], ns["n_f"], ns["B"], ns["padF"]
WX, PX, FY, bt = ns["WX"], ns["PX"], ns["FY"], ns["bt"]
paint, GREY, ACC, set_P, acc = ns["paint"], ns["GREY"], ns["ACC"], ns["set_P"], ns["acc"]
ACC_HEX = ns["ACC_HEX"]
T = math.radians(P0["pad_tilt"])
OLD_HUB = 38.04

def cradle_up(v, flare, pods=False):
    cr = 2 * P0["wall"]
    G["vertical_solid"](v, lambda o: rrect(P0["cradle_l"] + 2*o, P0["cradle_t"] + 2*o, cr + o), PX, FY, bt, P0["pods_top_z"],
                        P0["soft_r"], flare, [(0, G["BODY_SH"]), (0.5, G["BODY"]), (1, G["BODY_SH"])])
    if dot(v.d, (0, 0, 1)) < -0.05:
        v.poly(place(rrect(P0["well_l"], P0["well_t"], cr), (PX, FY, P0["pods_top_z"]), (1, 0, 0), (0, 1, 0)), "#141417")
    if pods:
        po = rrect(P0["pods_w"], P0["pods_t"], 9)
        pb = place(po, (PX, FY, P0["pods_top_z"]), (1, 0, 0), (0, 1, 0))
        pt_ = place(rrect(P0["pods_w"] - 3, P0["pods_t"] - 3, 8), (PX, FY, P0["pods_floor_z"] + P0["pods_h"]), (1, 0, 0), (0, 1, 0))
        g2 = v.grad(pb + pt_, [(0, "#D6D4D0"), (0.5, "#F4F3F1"), (1, "#D6D4D0")])
        v.solid(pb, pt_, g2, "#FBFAF8" if dot(v.d, (0, 0, 1)) < -0.05 else None)

def web(v, hi):
    """Curved fin in front of the stem: corner at the stem foot, tangent arc of radius web_r."""
    r = P0["web_r"]; ang = math.pi/2 + T
    tl = r / math.tan(ang/2)
    A = (P0["stem_y"], bt)                       # (y, z) corner
    u1 = (-1.0, 0.0)                             # along base, forward
    u2 = (math.sin(T), math.cos(T))              # up the stem front
    T1 = (A[0] + u1[0]*tl, A[1] + u1[1]*tl); T2 = (A[0] + u2[0]*tl, A[1] + u2[1]*tl)
    bx, by = u1[0] + u2[0], u1[1] + u2[1]; lb = math.hypot(bx, by); bx, by = bx/lb, by/lb
    dc = r / math.sin(ang/2); C = (A[0] + bx*dc, A[1] + by*dc)
    a1 = math.atan2(T1[1]-C[1], T1[0]-C[0]); a2 = math.atan2(T2[1]-C[1], T2[0]-C[0])
    da = a2 - a1
    while da > math.pi: da -= 2*math.pi
    while da < -math.pi: da += 2*math.pi
    arc = [(C[0] + r*math.cos(a1 + da*k/20), C[1] + r*math.sin(a1 + da*k/20)) for k in range(21)]
    hw = P0.get("web_w", P0["stem_w"])/2
    pal = ACC if hi else GREY
    # curved strips (front surface), lit by their normal
    for k in range(20):
        (y0, z0), (y1, z1) = arc[k], arc[k+1]
        quad = [(-hw, y0, z0), (hw, y0, z0), (hw, y1, z1), (-hw, y1, z1)]
        ny, nz = -(z1 - z0), (y1 - y0); L = math.hypot(ny, nz) or 1
        lit = max(0.0, (-ny * 0.6 + nz * 0.8) / L)
        def mix(c1, c2, t):
            c1 = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; c2 = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
            return "#" + "".join(f"{int(a + (b - a) * t):02x}" for a, b in zip(c1, c2))
        col = mix(pal["STEM_SH"], pal["STEM"], min(1.0, 0.35 + 0.8 * lit))
        v.poly(quad, col, col, 0.6)
    side = [(hw, A[0], A[1]), (hw, T1[0], T1[1])] + [(hw, y, z) for y, z in arc] + [(hw, T2[0], T2[1])]
    if dot(v.d, (1, 0, 0)) < 0:
        v.poly(side, pal["STEM_SH"], pal["STEM_SH"], 0.6)
    else:
        v.poly([(-hw, y, z) for _, y, z in side], pal["STEM_SH"], pal["STEM_SH"], 0.6)

def model(v, stage, hi=None, devices=False):
    """stage 0 = your model now, 1 = bigger blends, 2 = big collar, 3 = stem web."""
    paint(GREY)
    def go(name, fn, *a, **k):
        if name == hi: paint(ACC)
        fn(*a, **k)
        paint(GREY)
    big = stage >= 1
    G["draw_shadow"](v, 0, 0)
    set_P(soft_r=P0["base_edge_r"] if big else P0["soft_r"]); go("base", G["draw_base"], v)
    from_back = v.d[1] < -0.01
    def phone_group():
        set_P(hub_d=P0["hub_d"] if stage >= 2 else OLD_HUB, soft_r=P0["hub_back_r"] if stage >= 2 else P0["soft_r"])
        go("stem", G["draw_stem"], v)
        if stage >= 3 and not from_back: go("web", web, v, hi == "web")
        go("hub", G["draw_hub"], v)
        set_P()
        G["draw_pad"](v)
        if dot(v.d, n_f) < 0:
            v.poly(place(circle(P0["puck_pocket_d"]/2), add(padF, mul(n_f, 0.06)), ex, up_t), "#3A3A3E")
        if devices: G["draw_phone"](v, True)
        if stage >= 3 and from_back: go("web", web, v, hi == "web")
    def towers():
        set_P(soft_r=P0["tower_blend_r"] if big else P0["soft_r"]); go("post", G["draw_post"], v); set_P()
        if dot(v.d, (0, -1, 0)) < 0 and not devices:
            v.poly(place(circle(P0["watch_pocket_d"]/2), (WX, G["flat_y"] - 0.2, P0["watch_z"]), (1, 0, 0), (0, 0, 1)), "#3A3A3E")
        if devices: G["draw_watch"](v)
        go("cradle", cradle_up, v, P0["tower_blend_r"] if big else P0["soft_r"], devices)
    if from_back:
        towers(); phone_group()
    else:
        phone_group(); towers()
    set_P()

def view(stage, hi, cam, k, center, W=960, H=880, devices=False):
    v = mv(cam, k, center, W, H); model(v, stage, hi, devices)
    return v.W, v.H, inner(v.svg(v.W, v.H)).replace("{{clock}}", "#FF8A3D")

# ---------- target image ----------
def target():
    W, H = 1800, 1100
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#17181B"/>',
         '<text x="50" y="72" font-size="40" font-weight="700" fill="#F4F1EC" font-family="Arial">Draft: your dock after the parameter changes</text>',
         '<text x="52" y="108" font-size="20" fill="#A8A39B" font-family="Arial">Thicker 30 mm base (AirPods in a low tray), chunkier neck 40 to 26 wide, R60 web sweeping up the front, 55 mm collar, R10 base edge.</text>']
    vw, vh, b = view(3, None, "hero", 3.6, (0, 0, 72), 1100, 900, devices=True)
    o.append(f'<svg x="10" y="130" width="1100" height="900" viewBox="0 0 {vw} {vh}">{b}</svg>')
    for i, (cam, k, c, label) in enumerate([("side", 2.6, (0, 10, 72), "SIDE: THE WEB SWEEPS UP THE STEM"),
                                            ("rear34", 2.5, (0, 15, 75), "REAR: BIG COLLAR BEHIND THE PAD")]):
        y = 150 + i * 460
        vw, vh, b = view(3, None, cam, k, c, 640, 420)
        o.append(f'<rect x="1130" y="{y}" width="630" height="440" rx="14" fill="#1F2024"/>')
        o.append(f'<text x="1150" y="{y + 32}" font-size="17" font-weight="700" letter-spacing="2" fill="#A8A39B" font-family="Arial">{label}</text>')
        o.append(f'<svg x="1135" y="{y + 40}" width="620" height="395" viewBox="0 0 {vw} {vh}">{b}</svg>')
    o.append("</svg>")
    return "".join(o)
open(os.path.join(OUT, "upgrade-target.svg"), "w").write(target())

# ---------- booklet pages ----------
S = "Upgrade · Adaptive base (do after your current step)"
def ins_web():
    I = ns["Inset"](120, 110); v = I.view(55, 100, 1.4)
    r = P0["web_r"]; ang = math.pi/2 + T; tl = r / math.tan(ang/2)
    A = (P0["stem_y"], bt); u2 = (math.sin(T), math.cos(T))
    T1 = (A[0] - tl, bt); T2 = (A[0] + u2[0]*tl, A[1] + u2[1]*tl)
    bx, by = -1 + u2[0], u2[1]; lb = math.hypot(bx, by); bx, by = bx/lb, by/lb
    dc = r / math.sin(ang/2); C = (A[0] + bx*dc, A[1] + by*dc)
    a1 = math.atan2(T1[1]-C[1], T1[0]-C[0]); a2 = math.atan2(T2[1]-C[1], T2[0]-C[0])
    arc = [(C[0] + r*math.cos(a1 + (a2-a1)*k/24), C[1] + r*math.sin(a1 + (a2-a1)*k/24)) for k in range(25)]
    v.vis([(-35, bt), (40, bt)], closed=False)
    tc = P0["stem_t"] / math.cos(T)
    v.vis([A, (A[0] + u2[0]*75, A[1] + u2[1]*75), (A[0] + u2[0]*75 + tc, A[1] + u2[1]*75), (A[0] + tc, bt)], closed=False, fill="none")
    ns["fill_acc"](v, [A] + arc[::-1] if False else [A, T1] + arc + [T2])
    v.dim((T1[0], bt), (A[0], bt), -7, "L1 (on base top)", True)
    v.leader(((A[0] + T2[0])/2, (A[1] + T2[1])/2), (16, -4), "L2 (on stem front)")
    v.leader(arc[12], (-26, 14), "arc: web_r, tangent to L1 and L2", "end")
    return I.svg()

def ins_fillets():
    I = ns["Inset"](120, 70); v = I.view(60, 62, 1.0)
    rows = [("fillet 5  post to base", "soft_r", "tower_blend_r"), ("fillet 6  cradle to base", "soft_r", "tower_blend_r"),
            ("fillet 8  base top edge", "soft_r", "base_edge_r"), ("fillet 3  collar back", "soft_r", "hub_back_r")]
    for i, (a, b, c) in enumerate(rows):
        y = 12 + i * 14
        I.sh.text(6, y, a, 5.0); I.sh.text(66, y, b, 5.0); I.sh.text(84, y, "→", 5.0); I.sh.text(92, y, c, 5.0, weight="bold")
    I.sh.text(6, 66, "double-click the fillet in the timeline, change Radius, OK", 4.2)
    return I.svg()

pages = []
pages.append(page("U0", "Update the parameters", S, view(0, None, "hero", 3.0, (0, 0, 70)),
    do=[("Download", "new PhoneStandParameters.py"), ("Replace", "file in Scripts folder"), ("Scripts and Add-Ins", "Shift+S"),
        ("Run ▶", "PhoneStandParameters"), ("If pad extrude is red", "reselect regions, OK")],
    typ=[("web_r", "36 (new)"), ("hub_d", "38 → 55.4 (changed)"), ("hub_back_r", "6 (new)"), ("tower_blend_r", "8 (new)"), ("base_edge_r", "8 (new)")],
    check="Added 4, updated 1 · All derived values match"))
pages.append(page("U1", "Bigger blends", S, view(1, "post", "hero", 3.0, (0, 0, 60)),
    do=[("Fillet 5", "post to base"), ("Fillet 6", "cradle to base"), ("Fillet 8", "base top edge"), ("For each", "double-click > Radius > OK")],
    typ=[("tower_blend_r", "8 (fillets 5, 6)"), ("base_edge_r", "8 (fillet 8)")],
    inset=ins_fillets(), inset_title="EDIT THESE FILLETS", note="If fillet 6 fails: try tower_blend_r - 2, tell me."))
pages.append(page("U2", "Big collar", S, view(2, "hub", "rear34", 4.0, (0, 30, 100)),
    do=[("Nothing to draw", "hub grew to 55.4 in U0"), ("Fillet 3", "double-click in timeline"), ("Radius", "change, OK")],
    typ=[("hub_back_r", "6 (was soft_r)")],
    check="collar almost as wide as the pad, soft back"))
pages.append(page("U3", "Stem web", S, view(3, "web", "hero", 4.6, (0, -5, 45)),
    do=[("Create Sketch", "YZ plane, view RIGHT"), ("Intersect", "Dock body"), ("Line L1, L2", "from stem foot corner"),
        ("3-Point Arc", "L1 to L2"), ("Collinear, Tangent x2", "Trim to closed fin"), ("Extrude", "Symmetric, Join"),
        ("Fillet", "sides stem_r, base soft_r")],
    typ=[("web_r", "36 (arc)"), ("stem_w", "22 (extrude width)"), ("stem_r", "4"), ("soft_r", "3")],
    inset=ins_web(), check="web reaches 27.6 forward, 48.7 up"))
pages.append(page("✓", "Upgrade done", S, view(3, None, "hero", 3.0, (0, 0, 72), devices=True),
    do=[("Ctrl+S", "Adaptive base upgrade"), ("Carry on", "your next booklet step")],
    typ=[], note="Cable paths and underside steps are unchanged: the web is in front of the stem, cables run behind."))
for i, p in enumerate(pages):
    open(os.path.join(OUT, f"upg{i}.svg"), "w").write(p)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>']
html += pages; html.append("</body></html>")
open(os.path.join(OUT, "upgrade.html"), "w").write("".join(html))
print("ok", len(pages))
