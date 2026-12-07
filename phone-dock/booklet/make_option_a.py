"""Blueprint page: Option A underside (one AirPods channel), after removing steps 18-19."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
p3 = os.path.join(HERE, "make_booklet3.py")
src = open(p3).read(); src = src[:src.index("\npages = []\n")]
OUT = sys.argv[1]; a0 = sys.argv
ns = {"__file__": p3, "__name__": "x"}; sys.argv = [p3, OUT]; exec(compile(src, p3, "exec"), ns); sys.argv = a0
BP, shell, banner, dialog, D, P, f2 = ns["BP"], ns["shell"], ns["banner"], ns["dialog"], ns["D"], ns["P"], ns["f2"]
PX, FY = ns["PX"], ns["FY"]
import importlib, sys as _s
_s.path.insert(0, os.path.dirname(HERE))
import params_model as _pm
P0c = _pm.evaluate()
bl, bw, ch, cw = P["base_l"], P["base_w"], P["base_chamfer"], P0c["chan_w"]
def rect(cx, cy, w, h): return [(cx - w/2, cy - h/2), (cx + w/2, cy - h/2), (cx + w/2, cy + h/2), (cx - w/2, cy + h/2)]
plate = rect(0, P["plate_y"], P["plate_l"] + 1, P["plate_w"] + 1)
bend = [(PX - cw/2, FY - P["plug_hole_t"]/2), (PX + cw/2, FY - P["plug_hole_t"]/2), (PX + cw/2, FY + P["bend_r"]), (PX - cw/2, FY + P["bend_r"])]
y0, y1 = FY + P["bend_r"], bw/2 + cw          # slot centre start (bend pocket back end) and end (past the back edge)
b = BP(80, 210, 930, 800, -bl/2 - 6, bl/2 + 6, -bw/2 - 12, bw/2 + 12,
       "X (mm). Drawn from the TOP. In Fusion's BOTTOM view this is flipped top-to-bottom: FRONT (and the plug slot) is at the TOP of your screen", "Y (mm)", 5)
b.grid()
b.poly(D["pill_pts"](bl, bw) + [D["pill_pts"](bl, bw)[0]], "#8E8A84", "none", 2.2)
b.poly(D["pill_pts"](bl - 2*ch, bw - 2*ch) + [D["pill_pts"](bl - 2*ch, bw - 2*ch)[0]], "#8E8A84", "none", 1.2, dash="6 4")
b.grey(plate); b.grey(bend); b.grey(rect(PX, FY, P["plug_hole_w"], P["plug_hole_t"]))
b.label((0, P["plate_y"]), "plate pocket (done)", "#6B6862", 14)
b.label((PX - 8, FY + 4), "bend pocket (done)", "#6B6862", 13, "end")
for sx in (-1, 1):
    for sy in (-1, 1):
        pts = D["circle_pts"](sx * P["foot_x"], sy * P["foot_y"], P["foot_d"]/2)
        b.poly(pts + [pts[0]], "#8E8A84", "none", 1.4, dash="5 4")
b.label((P["foot_x"], P["foot_y"] + 8), "feet (step 20)", "#6B6862", 13)
# the new slot
r = cw/2
import math
slot = [(PX + r*math.cos(math.radians(a)), y1 + r*math.sin(math.radians(a))) for a in range(0, 181, 15)] + \
       [(PX + r*math.cos(math.radians(a)), y0 + r*math.sin(math.radians(a))) for a in range(180, 361, 15)]
b.new(slot)
b.poly([(PX, y0), (PX, y1)], "#1F5FBF", "none", 1.6, dash="10 5")
b.corner((PX, y0), f"start ({f2(PX)}, {f2(y0)})", -14, 30, "end")
b.corner((PX, y1), f"end ({f2(PX)}, {f2(y1)})", -14, -14, "end")
b.dim((PX - r, 40), (PX + r, 40), 0, f"chan_w = {f2(cw)}")
b.dim((0, -bw/2 + 3), (PX, -bw/2 + 3), 0, f"pods_x = {f2(PX)}")
b.dim((PX + 16, 0), (PX + 16, y1), 0, f"base_w / 2 + chan_w = {f2(y1)}")
b.pin(1, (PX, y0), "start ON middle of the bend pocket's back edge", -200, 60)
b.pin(2, (PX, y1), "end past the back edge of the base", -230, -20)
b.poly([(0, -bw/2 - 4), (0, bw/2 + 4)], "#1F5FBF", "none", 1.4, dash="12 4 3 4")
b.label((-bl/2 + 8, bw/2 - 4), "BACK (Y +)", "#6B6862", 14, "start")
b.label((-bl/2 + 8, -bw/2 + 6), "FRONT (Y −)", "#6B6862", 14, "start")
page = shell("18*", "AirPods channel (replaces 18 and 19)", "Option A · simplified underside · new parameter names · sketch on the base BOTTOM face",
    banner("SKETCH ON: base bottom face   VIEW: BOTTOM") + b.svg()
    + dialog(1060, 790, "EXTRUDE", [("Distance", f"chan_w   ({f2(cw)})", True), ("Operation", "Cut (going UP)", False)], 510),
    ["ViewCube BOTTOM. Create Sketch > the flat bottom face",
     "Project / Include > Project > the back edge of the bend pocket (the short edge nearest the back)",
     "Slot > Center to Center Slot: pin 1 on the MIDPOINT of that projected edge, pin 2 past the back edge of the base. Width about 6. Esc",
     "Horizontal/Vertical on the slot's dashed centre line",
     "D: slot width (side to side) > chan_w",
     "D: origin > slot centre line (along X) > pods_x",
     "D: origin > end centre point (along Y) > base_w / 2 + chan_w",
     "FINISH SKETCH, rename AirPods channel",
     "E > slot regions inside the base > Cut UP > box below > OK"],
    check="BACK view: one 5.60 x 5.60 opening under the AirPods side. Then do steps 20 (feet) and 21 (plate body).")
open(os.path.join(OUT, "option_a.svg"), "w").write(page)
print("ok")
