"""Lego-style blueprint pages for step 22: phone, camera bump, MagSafe puck, watch puck, AirPods case, watch."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
p3 = os.path.join(HERE, "make_booklet3.py")
src = open(p3).read(); src = src[:src.index("\npages = []\n")]
OUT = sys.argv[1]; a0 = sys.argv
ns = {"__file__": p3, "__name__": "x"}; sys.argv = [p3, OUT]; exec(compile(src, p3, "exec"), ns); sys.argv = a0
BP, shell, banner, dialog, D, P, f2, v3d, img3d = [ns[k] for k in ("BP", "shell", "banner", "dialog", "D", "P", "f2", "v3d", "img3d")]
n2 = ns["ns"]
place, circle, rrect, add, mul = n2["place"], n2["circle"], n2["rrect"], n2["add"], n2["mul"]
ex, up_t, n_f = n2["ex"], n2["up_t"], n2["n_f"]
padF = n2["G"]["padF"]
G = n2["G"]
PX, FY, WX = n2["PX"], n2["FY"], n2["WX"]
ORANGE, ORANGE_D = "#F28C18", "#B35F00"
rp = D["round_poly"]
pages = []
S = "Step 22 · model the devices · New Body each, in the folder Reference (not printed)"

def ring(pts): return pts + [pts[0]]

def phone_face(v):
    o = rrect(P["phone_h"], P["phone_w"], P["phone_r"])
    v.poly(place(o, add(padF, mul(n_f, P["phone_t"] + 0.2)), ex, up_t), ORANGE, ORANGE_D, 3, op=0.55)
def phone_back(v):
    o = rrect(P["phone_h"], P["phone_w"], P["phone_r"])
    v.poly(place(o, add(padF, mul(n_f, -0.2)), ex, up_t), ORANGE, ORANGE_D, 3, op=0.35)
    cs = P["phone_h"]/2 - P["cam_in"] - P["cam_h"]/2; ct = P["phone_w"]/2 - P["cam_in"] - P["cam_w"]/2
    v.poly(place(rrect(P["cam_h"], P["cam_w"], 6.4), add(padF, add(mul(ex, cs), add(mul(up_t, ct), mul(n_f, -P["cam_t"] - 0.3)))), ex, up_t), ORANGE, ORANGE_D, 3)
def mag_puck(v):
    v.poly(place(circle(P["mag_d"]/2), add(padF, mul(n_f, 0.3)), ex, up_t), ORANGE, ORANGE_D, 3)
def watch_puck(v):
    v.poly(place(circle(P["watch_d"]/2), (WX, G["flat_y"] - 0.4, P["watch_z"]), (1, 0, 0), (0, 0, 1)), ORANGE, ORANGE_D, 3)
def pods(v):
    pb = place(rrect(P["pods_w"], P["pods_t"], 8), (PX, FY, P["cradle_h"]), (1, 0, 0), (0, 1, 0))
    pt = place(rrect(P["pods_w"] - 3, P["pods_t"] - 3, 8), (PX, FY, P["well_z"] + P["pods_h"]), (1, 0, 0), (0, 1, 0))
    v.solid(pb, pt, ORANGE, "#FFC466")

# ---------- 22.1 phone outline sketch (pad plane, centred on the pad) ----------
hw, hh = P["phone_h"]/2, P["phone_w"]/2
b = BP(80, 200, 930, 820, -hw - 12, hw + 12, -hh - 22, hh + 22, "along the X axis (mm, from the pad centre)", "up the pad face (mm)", 5)
b.grid()
b.poly(ring(D["circle_pts"](0, 0, P["pad_d"]/2)), "#8E5CC9", "none", 2.4)
b.poly(ring(D["circle_pts"](0, 0, P["pad_pocket"]/2)), "#8E5CC9", "none", 1.4, dash="6 4")
b.poly([(-hw - 10, -hh - 16), (hw + 10, -hh - 16)], "#8E5CC9", "none", 2, dash="14 5")
b.label((-hw - 8, -hh - 19), "projected X axis (keeps the phone level)", "#8E5CC9", 13, "start")
R = rp([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)], P["phone_r"])
b.new(ring(R))
b.dim((-hw, hh), (hw, hh), 30, f"phone_h = {f2(P['phone_h'])}")
b.dim((hw, -hh), (hw, hh), -40, f"phone_w = {f2(P['phone_w'])}")
b.pin(1, (0, 0), "centre ON the pad circle's centre point", 120, -60)
b.pin(2, (-hw + P["phone_r"]*0.3, hh - P["phone_r"]*0.3), f"4 corners: sketch fillet phone_r = {f2(P['phone_r'])}", 60, 70)
b.pin(3, (0, -hh), "long edge Parallel to the X axis line", 150, 55)
b.label((0, P["pad_d"]/2 + 2), "pad edge (projected)", "#8E5CC9", 13)
pages.append(shell("22.1", "Phone: sketch the outline", S,
    banner("SKETCH ON: pad front face   VIEW: FRONT") + b.svg(),
    ["ViewCube FRONT. Create Sketch > click the flat ring on the front of the pad (not the pocket floor)",
     "Project / Include > Project > click the pad's outer circle edge > OK",
     "Project / Include > Project > browser Origin > X Axis > OK",
     "Center Rectangle: click the circle's centre point (pin 1), drag a wide rectangle. Esc",
     "Parallel: long bottom edge + projected X axis line (pin 3)",
     "D: long edge > phone_h. D: short edge > phone_w",
     "MODIFY > Fillet (sketch): click all 4 corners, type phone_r (pin 2)",
     "FINISH SKETCH. Rename: Phone outline"],
    check="All black. Rectangle 149.61 x 71.45, level, centred on the pad, corners R12.80."))

# ---------- 22.2 phone extrude + fillet ----------
pages.append(shell("22.2", "Phone: extrude and round the edges", S,
    banner("3D VIEW (after OK)") + img3d(v3d(22, None, "hero", 4.2, (0, 20, 110), phone_face), 40, 190, 980, 520)
    + dialog(70, 730, "EXTRUDE", [("Profiles", "inside the rectangle only", False), ("Distance", f"phone_t  ({f2(P['phone_t'])}) forward", True), ("Operation", "New Body", False)], 470)
    + dialog(560, 730, "FILLET", [("Edges", "front loop + back loop", False), ("Radius", f"phone_edge  ({f2(P['phone_edge'])})", True)], 450),
    ["Press E. Click inside the rectangle; Shift-click every piece inside it (the pad circle splits it). Nothing outside",
     "Distance: phone_t, pointing FORWARD (away from the dock). Operation: New Body. OK",
     "Browser > Bodies: rename the new body iPhone 16 Pro, drag it into Reference (not printed)",
     "Press F. Click the front edge loop, orbit, click the back edge loop",
     "Radius: phone_edge. OK"],
    check="Phone floats in landscape on the pad. I: phone bottom edge to top of watch post is about 14.5."))

# ---------- 22.3 camera bump sketch ----------
cs0, cs1 = hw - P["cam_in"] - P["cam_h"], hw - P["cam_in"]
ct1, ct0 = hh - P["cam_in"], hh - P["cam_in"] - P["cam_w"]
b = BP(80, 200, 930, 820, -10, hw + 12, -hh - 12, hh + 14, "along the X axis (mm, from the pad centre)", "up the pad face (mm)", 5)
b.grid()
b.poly(ring(rp([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)], P["phone_r"])), "#8E5CC9", "none", 2.4)
b.poly(ring(D["circle_pts"](0, 0, P["pad_d"]/2)), "#8E5CC9", "none", 1.6, dash="6 4")
bump = rp([(cs0, ct0), (cs1, ct0), (cs1, ct1), (cs0, ct1)], 6.4)
b.new(ring(bump))
cx, cy = (cs0 + cs1)/2, (ct0 + ct1)/2
dx, dy = P["cam_h"]/4, P["cam_w"]/4
for (sx, sy, d) in ((-1, 1, P["lens_d"]), (1, 1, P["lens_d"]), (1, -1, P["lens_d"]), (-1, -1, P["flash_d"])):
    b.poly(ring(D["circle_pts"](cx + sx*dx, cy + sy*dy, d/2)), ORANGE_D, "#FFE7C4", 2)
b.poly([(cs0, ct0), (cs1, ct1)], "#1F5FBF", "none", 1.2, dash="6 4")
b.dim((cs0, ct1), (cs1, ct1), 30, f"cam_h = {f2(P['cam_h'])}")
b.dim((cs0, ct0), (cs0, ct1), 120, f"cam_w = {f2(P['cam_w'])}")
b.poly(ring(D["circle_pts"](0, 0, 1.2)), "#8E5CC9", "#8E5CC9", 2)
b.dim((0, -hh - 4), (cs1, -hh - 4), 0, f"phone_h / 2 - cam_in = {f2(cs1)}")
b.dim((hw + 4, 0), (hw + 4, ct1), 0, f"phone_w / 2 - cam_in = {f2(ct1)}")
b.pin(1, (cx, cy), "Midpoint of the diagonal = bump centre", -260, -30)
b.pin(2, (cx + dx, cy + dy), f"3 lenses lens_d = {f2(P['lens_d'])}, cam_h/4 and cam_w/4 from centre", -120, 150)
b.pin(3, (cx - dx, cy - dy), f"flash flash_d = {f2(P['flash_d'])}", -200, 60)
b.pin(4, (cs0, ct0), "corners: sketch fillet phone_r / 2 = 6.40 (approx.)", -40, 100)
pages.append(shell("22.3", "Phone: camera bump sketch", S,
    banner("SKETCH ON: pad front face   VIEW: FRONT") + b.svg(),
    ["Create Sketch > the pad front face again. ViewCube FRONT",
     "Project > the pad's outer circle edge (gives the pad centre point). Do NOT measure from the phone's back edges: the edge round makes them 2.3 smaller",
     "2-Point Rectangle at the RIGHT end, near the TOP edge. Esc",
     "D: width > cam_h. D: height > cam_w",
     "D: pad centre > outer (end) edge > phone_h / 2 - cam_in. D: pad centre > top edge > phone_w / 2 - cam_in",
     "Sketch fillet the 4 corners: phone_r / 2 (pin 4)",
     "Optional: construction diagonal, centre = its Midpoint (pin 1). 3 lens circles lens_d and 1 flash circle flash_d, centres cam_h / 4 across and cam_w / 4 up/down from the centre",
     "FINISH SKETCH. Rename: Camera bump"],
    check="All black. Width 36.90, height 38.20. Inner edge 33.20 from the pad centre: 1.5 clear of the pad (cam_gap)."))

# ---------- 22.4 bump extrude + combine ----------
pages.append(shell("22.4", "Phone: extrude the bump and join", S,
    banner("3D VIEW FROM BEHIND (after OK)") + img3d(v3d(22, None, "rear34", 4.0, (0, 30, 110), phone_back), 40, 190, 980, 520)
    + dialog(70, 730, "EXTRUDE", [("Profiles", "bump (and lenses)", False), ("Distance", f"cam_t  ({f2(P['cam_t'])}) BACK", True), ("Operation", "New Body", False)], 470)
    + dialog(560, 730, "COMBINE", [("Target body", "iPhone 16 Pro", False), ("Tool bodies", "bump (+ lenses)", False), ("Operation", "Join", False)], 450),
    ["Press E. Click the bump region (and the lens rings if drawn)",
     "Distance: cam_t pointing BACKWARD (towards the dock). New Body. OK",
     "Optional: E > the 3 lens circles > 1 mm further back > New Body > OK",
     "MODIFY > Combine: Target iPhone 16 Pro, Tool bodies = bump (+ lenses), Operation Join, OK",
     "Ctrl+S: Step 22 phone"],
    check="ViewCube BACK: bump at the phone's right end, clear of the pad edge."))

# ---------- 22.5 MagSafe puck ----------
b = BP(80, 200, 930, 820, -36, 36, -36, 36, "along the X axis (mm, from the pad centre)", "up the pad face (mm)", 5)
b.grid()
b.poly(ring(D["circle_pts"](0, 0, P["pad_d"]/2)), "#8E5CC9", "none", 2.4)
b.poly(ring(D["circle_pts"](0, 0, P["pad_pocket"]/2)), "#8E5CC9", "none", 2.0)
b.new(ring(D["circle_pts"](0, 0, P["mag_d"]/2)))
b.dim((-P["mag_d"]/2, 0), (P["mag_d"]/2, 0), 0, f"mag_d = {f2(P['mag_d'])}")
b.pin(1, (P["mag_d"]/2*0.7, P["mag_d"]/2*0.7), "Concentric with the pocket edge", 30, -90)
b.label((0, P["pad_pocket"]/2 + 1.5), f"pocket edge  pad_pocket = {f2(P['pad_pocket'])}", "#8E5CC9", 13)
pages.append(shell("22.5", "MagSafe charger (puck)", S,
    banner("SKETCH ON: puck pocket FLOOR   VIEW: FRONT") + b.svg()
    + dialog(1060, 790, "EXTRUDE", [("Distance", f"mag_t  ({f2(P['mag_t'])}) forward", True), ("Operation", "New Body", False)], 510),
    ["Hide the iPhone body (eye icon) so you can click the pocket",
     "Create Sketch > click the pocket FLOOR (the flat face inside the pad pocket)",
     "Center Diameter Circle near the centre. Esc",
     "Concentric: new circle + pocket edge (pin 1)",
     "D: circle > mag_d",
     "FINISH, rename MagSafe puck. E > circle > box below > OK",
     "Rename body MagSafe puck, into the folder. Show the iPhone again"],
    check="Puck fills the pocket: its front is flush with the pad face (pocket depth = mag_t)."))

# ---------- 22.6 watch puck ----------
b = BP(80, 200, 930, 820, -22, 22, -22, 22, "along X (mm, from the watch pocket centre)", "up (mm)", 2)
b.grid()
b.poly(ring(D["circle_pts"](0, 0, P["post_pocket"]/2)), "#8E5CC9", "none", 2.2)
b.new(ring(D["circle_pts"](0, 0, P["watch_d"]/2)))
b.dim((-P["watch_d"]/2, 0), (P["watch_d"]/2, 0), 0, f"watch_d = {f2(P['watch_d'])}")
b.pin(1, (P["watch_d"]/2*0.7, P["watch_d"]/2*0.7), "Concentric with the pocket edge", 30, -80)
b.label((0, P["post_pocket"]/2 + 1), f"pocket edge  post_pocket = {f2(P['post_pocket'])}", "#8E5CC9", 13)
pages.append(shell("22.6", "Watch charger (puck)", S,
    banner("SKETCH ON: watch pocket FLOOR   VIEW: FRONT") + b.svg()
    + dialog(1060, 790, "EXTRUDE", [("Distance", f"watch_t  ({f2(P['watch_t'])}) forward", True), ("Operation", "New Body", False)], 510),
    ["Create Sketch > click the FLOOR of the round pocket in the watch post",
     "Center Diameter Circle near its centre. Esc",
     "Concentric: new circle + pocket edge (pin 1)",
     "D: circle > watch_d",
     "FINISH, rename Watch puck. E > circle > box below > OK",
     "Rename body Watch puck, into the folder"],
    check="Puck fills the pocket, front flush with the post face plane."))

# ---------- 22.7 AirPods ----------
b = BP(80, 200, 930, 820, PX - 40, PX + 40, FY - 20, FY + 20, "X (mm, from the origin)", "Y (mm)", 5)
b.grid()
cl, cw_ = P["cradle_l"], P["cradle_w"]
b.poly(ring(rp([(PX - cl/2, FY - cw_/2), (PX + cl/2, FY - cw_/2), (PX + cl/2, FY + cw_/2), (PX - cl/2, FY + cw_/2)], 2*P["wall"])), "#8E5CC9", "none", 2.2)
b.poly(ring(rp([(PX - P["well_l"]/2, FY - P["well_w"]/2), (PX + P["well_l"]/2, FY - P["well_w"]/2), (PX + P["well_l"]/2, FY + P["well_w"]/2), (PX - P["well_l"]/2, FY + P["well_w"]/2)], 2*P["wall"])), "#8E5CC9", "none", 2.0)
pw, pt_ = P["pods_w"]/2, P["pods_t"]/2
b.new(ring([(PX - pw, FY - pt_), (PX + pw, FY - pt_), (PX + pw, FY + pt_), (PX - pw, FY + pt_)]))
b.dim((PX - pw, FY + pt_), (PX + pw, FY + pt_), 30, f"pods_w = {f2(P['pods_w'])}")
b.dim((PX + pw, FY - pt_), (PX + pw, FY + pt_), -40, f"pods_t = {f2(P['pods_t'])}")
b.pin(1, (PX, FY), "centre: X pods_x = 55, Y -front_y = 15 (front)", -60, 140)
b.label((PX, FY + cw_/2 + 1.5), "well and cradle (purple)", "#8E5CC9", 13)
pages.append(shell("22.7", "AirPods Pro 2 case", S,
    banner("SKETCH ON: AirPods well FLOOR   VIEW: TOP") + b.svg()
    + dialog(1060, 760, "EXTRUDE", [("Distance", f"pods_h  ({f2(P['pods_h'])}) UP", True), ("Operation", "New Body", False)], 510),
    ["ViewCube TOP. Create Sketch > the well FLOOR",
     "Center Rectangle near the well centre (not on the plug socket). Esc",
     "D: X edge > pods_w. D: Y edge > pods_t",
     "D: origin > centre along X > pods_x. Along Y > -front_y",
     "FINISH, rename AirPods case. E > rectangle (Shift-click any pieces split by the socket) > box below > OK",
     "Fillet: 4 vertical edges 2 * wall, then top edge loop 5",
     "Rename body AirPods Pro 2, into the folder"],
    check="Case stands in the well: 45.2 tall, 0.5 gap all round, top 75.3 above the table."))

# ---------- 22.8 watch (optional) ----------
pages.append(shell("22.8", "Watch (optional) and finish", S,
    banner("3D VIEW (all devices)") + img3d(v3d(22, "watch", "hero", 3.2, (0, 0, 70)), 40, 190, 980, 880),
    ["Create Sketch > the Watch face plane (browser: Construction). ViewCube FRONT",
     "Center Rectangle over the watch puck. Coincident its centre with the puck centre (project the puck edge first)",
     "D: both edges > watch_w (square). Sketch fillet 4 corners 10",
     "FINISH, rename Watch. E > 10 forward > New Body > OK. Rename body Watch, into the folder",
     "Check every new sketch is fully constrained (all black)",
     "Ctrl+S: Step 22 devices. Next: step 23 (looks, renders, drawing, export)"],
    check="Front view: phone, watch and AirPods all in place, nothing overlapping the dock."))

for i, pg in enumerate(pages):
    open(os.path.join(OUT, f"dev_{i}.svg"), "w").write(pg)
html = ['<!doctype html><html><head><meta charset="utf-8"><style>@page{size:1600px 1131px;margin:0}body{margin:0}svg{display:block;page-break-after:always}</style></head><body>'] + pages + ["</body></html>"]
open(os.path.join(OUT, "devices.html"), "w").write("".join(html))
print("ok", len(pages))
