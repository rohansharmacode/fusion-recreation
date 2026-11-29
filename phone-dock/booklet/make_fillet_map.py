import sys, os, math
path = "/home/user/fusion-recreation/phone-dock/booklet/make_booklet.py"
src = open(path).read(); src = src[:src.index("# ---------- pages ----------")]
sys.argv = [path, sys.argv[1]]
ns = {"__file__": path, "__name__": "x"}; exec(compile(src, path, "exec"), ns)
G, P, mv, model = ns["G"], ns["P0"], ns["make_view"], ns["model"]
add, mul, ex, up_t, n_f, B, padF = ns["add"], ns["mul"], ns["ex"], ns["up_t"], ns["n_f"], ns["B"], ns["padF"]
WX, PX, FY, bt = ns["WX"], ns["PX"], ns["FY"], ns["bt"]
W, H = 1600, 1131
v = mv("hero", 3.9, (0, 0, 62), W=1100, H=1000)
model(v, 11, None)
svg3d = ns["inner"](v.svg(v.W, v.H)).replace("{{clock}}", "#FF8A3D")
T = math.radians(P["pad_tilt"]); tc = P["stem_t"]/math.cos(T)
hw = lambda z: (P["stem_w_foot"] + (P["stem_w"] - P["stem_w_foot"]) * (z - bt) / (P["pad_z"] - bt)) / 2
zs = bt + 45
todo = [
 ("1", "4 long stem edges", "stem_r = 4", (hw(zs), P["stem_y"] + (zs - bt) * math.tan(T), zs), (330, -60)),
 ("2", "stem to base loop", "foot_blend_r = 8", (-P["stem_w_foot"]/2 - 3, P["stem_y"] + 3, bt + 0.5), (-40, -300)),
 ("3", "hub back edge (behind the pad)", "soft_r = 3", add(add(B, mul(n_f, -P["hub_t"])), mul(ex, P["hub_d"]/2)), (300, -30)),
 ("4", "pad back rim + front rim", "fillet_r = 2", add(add(B, mul(n_f, P["pad_t"])), mul(ex, P["pad_d"]/2)), (260, -80)),
 ("5", "post to base", "soft_r = 3", (WX + P["post_d"]/2*0.7, FY - P["post_d"]/2*0.7, bt), (-260, 110)),
 ("6", "cradle to base", "soft_r = 3", (PX - 10, FY - P["cradle_t"]/2 - 2.5, bt), (-60, 190)),
 ("7", "cradle top outer edge", "soft_r = 3", (PX + 22, FY - P["cradle_t"]/2, P["pods_top_z"]), (220, 60)),
 ("8", "base top edge (pill outline)", "soft_r = 3", (-20, -P["base_w"]/2, bt), (-230, 120)),
]
done = [
 ("A", "post top (step 3)", "R6", (WX - 6, FY - P["post_d"]/2 + 3, P["post_h"]), (-180, -90)),
 ("B", "cradle corners (step 4)", "R8", (PX + P["cradle_l"]/2 - 3, FY - P["cradle_t"]/2 + 3, bt + 12), (230, 140)),
 ("C", "bottom chamfer (step 2)", "3 x 45°", (60, -P["base_w"]/2, 1.5), (200, 90)),
 ("D", "well corners (step 5)", "R8", (PX + P["well_l"]/2 - 4, FY + P["well_t"]/2 - 4, P["pods_top_z"]), (230, -120)),
]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>',
     '<text x="40" y="70" font-size="40" font-weight="700" font-family="Arial" fill="#1B1B1E">Where the fillets go</text>',
     '<text x="42" y="108" font-size="22" font-family="Arial" fill="#6B6862">Orange 1 to 8: still to do in step 11 (one Fillet each, in this order).  Grey A to D: already done.</text>',
     f'<svg x="20" y="110" width="1100" height="1000" viewBox="0 0 {v.W} {v.H}">{svg3d}']
def mark(lbl, pt, off, col, txtcol, dashed=False):
    x, y = v.p(pt); tx, ty = x + off[0], y + off[1]
    d = ' stroke-dasharray="8 6"' if dashed else ""
    o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{col}" stroke-width="3"{d}/>')
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{col}" stroke="#fff" stroke-width="2"/>')
    o.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="24" fill="{col}"/>')
    o.append(f'<text x="{tx:.1f}" y="{ty+9:.1f}" font-size="26" font-weight="700" text-anchor="middle" font-family="Arial" fill="{txtcol}">{lbl}</text>')
for l, _, _, pt, off in done: mark(l, pt, off, "#8E8A84", "#fff")
for l, name, _, pt, off in todo: mark(l, pt, off, "#F28C18", "#fff", dashed=(l == "3"))
o.append("</svg>")
y = 170
o.append(f'<text x="1140" y="{y}" font-size="20" font-weight="700" letter-spacing="2" fill="#6B6862" font-family="Arial">TO DO (STEP 11)</text>')
for l, name, r, _, _ in todo:
    y += 52
    o.append(f'<circle cx="1158" cy="{y-8}" r="18" fill="#F28C18"/><text x="1158" y="{y}" font-size="20" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{l}</text>')
    o.append(f'<text x="1188" y="{y-10}" font-size="19" font-weight="700" fill="#1B1B1E" font-family="Arial">{name}</text>')
    o.append(f'<text x="1188" y="{y+13}" font-size="18" fill="#B35F00" font-family="Consolas, monospace">{r}</text>')
y += 70
o.append(f'<text x="1140" y="{y}" font-size="20" font-weight="700" letter-spacing="2" fill="#6B6862" font-family="Arial">ALREADY DONE</text>')
for l, name, r, _, _ in done:
    y += 48
    o.append(f'<circle cx="1158" cy="{y-8}" r="18" fill="#8E8A84"/><text x="1158" y="{y}" font-size="20" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial">{l}</text>')
    o.append(f'<text x="1188" y="{y}" font-size="19" fill="#1B1B1E" font-family="Arial">{name}  <tspan fill="#6B6862">{r}</tspan></text>')
o.append('<text x="40" y="1100" font-size="18" fill="#6B6862" font-family="Arial">3 (dashed) is on the back of the hub: orbit round to the back to click it. Hidden edges: orbit until you see them before clicking.</text>')
o.append("</svg>")
open(os.path.join(sys.argv[1], "fillet-map.svg"), "w").write("".join(o))
print("ok")
