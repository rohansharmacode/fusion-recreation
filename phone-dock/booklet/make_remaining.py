"""Remaining steps after the simplified underside: 20 feet, 22 devices (stand-ins), 23 finish. New parameter names."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
p3 = os.path.join(HERE, "make_booklet3.py")
src = open(p3).read(); src = src[:src.index("\npages = []\n")]
OUT = sys.argv[1]; a0 = sys.argv
ns = {"__file__": p3, "__name__": "x"}; sys.argv = [p3, OUT]; exec(compile(src, p3, "exec"), ns); sys.argv = a0
BP, shell, banner, dialog, D, P, f2, v3d, img3d = ns["BP"], ns["shell"], ns["banner"], ns["dialog"], ns["D"], ns["P"], ns["f2"], ns["v3d"], ns["img3d"]
W = 1600
bl, bw, ch = P["base_l"], P["base_w"], P["base_chamfer"]
pages = []

# ---- 20 feet
b = BP(80, 210, 930, 800, -bl/2 - 6, bl/2 + 6, -bw/2 - 12, bw/2 + 12,
       "X (mm). Drawn from the TOP. In Fusion's BOTTOM view FRONT is at the TOP of your screen", "Y (mm)", 5)
b.grid()
b.poly(D["pill_pts"](bl, bw) + [D["pill_pts"](bl, bw)[0]], "#8E8A84", "none", 2.2)
b.poly(D["pill_pts"](bl - 2*ch, bw - 2*ch) + [D["pill_pts"](bl - 2*ch, bw - 2*ch)[0]], "#8E8A84", "none", 1.2, dash="6 4")
for sx in (-1, 1):
    for sy in (-1, 1):
        c = (sx * P["foot_x"], sy * P["foot_y"]); pts = D["circle_pts"](*c, P["foot_d"]/2)
        b.poly(pts + [pts[0]], "#B35F00", "#FFD7A3", 3)
        b.corner(c, f"({f2(c[0])}, {f2(c[1])})", 12 if sx > 0 else -12, -12, "start" if sx > 0 else "end")
b.poly([(0, -bw/2 - 4), (0, bw/2 + 4)], "#1F5FBF", "none", 1.4, dash="12 4 3 4")
b.poly([(-bl/2 - 4, 0), (bl/2 + 4, 0)], "#1F5FBF", "none", 1.4, dash="12 4 3 4")
b.dim((0, -bw/2 + 2), (P["foot_x"], -bw/2 + 2), 0, f"foot_x = {f2(P['foot_x'])}")
b.dim((P["foot_x"] + 12, 0), (P["foot_x"] + 12, P["foot_y"]), 0, f"foot_y = {f2(P['foot_y'])}")
b.pin(1, (P["foot_x"], P["foot_y"]), "draw this one: diameter foot_d = 10.00", -230, -40)
b.pin(2, (-P["foot_x"], P["foot_y"]), "Mirror about the Y line", 60, -60)
b.pin(3, (P["foot_x"], -P["foot_y"]), "then both about the X line", -220, 50)
pages.append(shell("20", "Foot pockets (to scale)", "Step 20 · base bottom face · ViewCube BOTTOM",
    banner("SKETCH ON: base bottom face") + b.svg()
    + dialog(1060, 790, "EXTRUDE", [("Distance", f"foot_depth   ({f2(P['foot_depth'])})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["ViewCube BOTTOM. Create Sketch > the flat bottom face",
     "Two construction lines through the origin: one along X, one along Y (Line, Esc, select, press X, Horizontal/Vertical)",
     "Center Diameter Circle near one corner (pin 1)",
     "D: circle > foot_d. D: origin > centre along X > foot_x, along Y > foot_y",
     "Mirror the circle about the Y line (pin 2), then both about the X line (pin 3): 4 circles",
     "FINISH, rename Feet. E > the 4 circles > Cut > box below > OK"],
    check="4 pockets at (±80, ±30), 10 across, 2 deep. Rubber feet stand 1 mm proud (foot_up)."))

# ---- 22 devices: overview + each body
def devs_page():
    rows = [("iPhone", "pad front face (ring round the pocket)", "Center Rectangle on the pad centre: phone_h x phone_w, long side level. Sketch fillets phone_r", "phone_t forward, New Body. Fillet both edge loops phone_edge"),
            ("MagSafe puck", "puck pocket floor", "Circle concentric with the pocket: mag_d", "mag_t forward, New Body"),
            ("Watch puck", "watch pocket floor", "Circle concentric with the pocket: watch_d", "watch_t forward, New Body"),
            ("AirPods case", "AirPods well floor", "Center Rectangle on the well centre: pods_w x pods_t", "pods_h up, New Body. Fillet vertical edges 2 * wall, top loop 5"),
            ("Watch (optional)", "Watch face plane (post_face)", "Center Rectangle watch_w square on the puck centre, bottom edge on chin_z. Sketch fillets 10", "10 forward, New Body")]
    o = []
    y = 690
    o.append(f'<text x="40" y="{y - 14}" font-size="17" font-weight="700" fill="#6B6862" letter-spacing="2" font-family="Arial">EACH BODY = 1 SKETCH + 1 EXTRUDE (New Body)</text>')
    for i, (n, plane, sk, ext) in enumerate(rows):
        yy = y + i * 80
        o.append(f'<rect x="36" y="{yy}" width="990" height="72" rx="10" fill="#FFFFFF" stroke="#E2DFDA" stroke-width="2"/>')
        o.append(f'<text x="52" y="{yy + 28}" font-size="18" font-weight="700" fill="#1B1B1E" font-family="Arial">{n}</text>')
        o.append(f'<text x="52" y="{yy + 54}" font-size="14" fill="#6B6862" font-family="Arial">on: {plane}</text>')
        o.append(f'<text x="330" y="{yy + 28}" font-size="14" fill="#1B1B1E" font-family="Arial">{sk}</text>')
        o.append(f'<text x="330" y="{yy + 54}" font-size="14" fill="#B35F00" font-family="Arial">{ext}</text>')
    return "".join(o)
pages.append(shell("22", "Model the devices (stand-ins)", "Step 22 · simple bodies from the parameters · never insert downloaded models",
    banner("WHAT IT LOOKS LIKE AFTER STEP 22") + img3d(v3d(22, None, "hero", 3.0, (0, 0, 70)), 40, 190, 980, 480) + devs_page(),
    ["Browser: right-click Bodies > New Folder > name it Reference (not printed)",
     "Build the 5 bodies in the table, one sketch + one extrude each, Operation: New Body",
     "Rename each body (iPhone 16 Pro, MagSafe puck, Watch puck, AirPods Pro 2, Watch) and drag it into the folder",
     "Every sketch fully constrained, every size typed as a parameter name",
     "Ctrl+S: Step 22 devices"],
    check="FRONT view: phone floats 14.5 above the post and 17 above the AirPods case. All 5 bodies sit in their pockets."))

# ---- 23 finish
fin = (dialog(1060, 600, "RENDER", [("Image size", "1920 x 1080", False), ("Renderer", "Local", False), ("Quality", "Final", False)], 510))
pages.append(shell("23", "Look, renders, drawing, export", "Step 23 · deliverables",
    banner("RENDER VIEW (example)") + img3d(v3d(22, None, "rear34", 3.0, (0, 10, 70)), 40, 190, 980, 880),
    ["Appearance (A): Dock = matte plastic; stem, hub, pad faces = anodized aluminium; devices = glass/titanium/white plastic",
     "Workspace > RENDER. Scene Settings: Photo Booth, dark background",
     "Named Views: Hero, Front, Side, Rear. Render each 1920 x 1080 Final, save PNG",
     "Hide the Reference folder. File > New Drawing > From Design: Dock, ISO, A3, 1:2: front, top, right, iso + section; dimensions; title block; Export PDF",
     "File > Export .f3d. Right-click Dock > Save As Mesh > STL",
     "Before submitting: hide all sketches, rename sketches, check every sketch is fully constrained"],
    check="Hand in: 4 PNG renders, drawing PDF, .f3d, STL."))

for i, pg in enumerate(pages):
    open(os.path.join(OUT, f"rem_{i}.svg"), "w").write(pg)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>'] + pages + ["</body></html>"]
open(os.path.join(OUT, "remaining.html"), "w").write("".join(html))
print("ok", len(pages))
