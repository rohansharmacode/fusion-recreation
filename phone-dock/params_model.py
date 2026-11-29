"""Single source of truth for the floating-pad dock parameters.

Each entry: (name, expression, unit, starred, comment).
Expressions use Fusion syntax. The same list feeds PhoneStandParameters.py
(copied in) and the render generator. Lengths in mm, angles in deg.
"""
import math

PARAMS = [
    # --- iPhone 16 Pro (Apple accessory design drawing) ---
    ("phone_h", "149.61", "mm", True, "iPhone 16 Pro height (Apple drawing)"),
    ("phone_w", "71.45", "mm", True, "iPhone 16 Pro width (Apple drawing)"),
    ("phone_t", "8.25", "mm", True, "iPhone 16 Pro thickness (Apple drawing)"),
    ("phone_corner_r", "12.8", "mm", False, "Phone plan corner radius (Apple drawing)"),
    ("phone_edge_r", "2.3", "mm", False, "Phone side edge radius (Apple drawing)"),
    ("bezel", "2.44", "mm", False, "Screen black border (Apple drawing)"),
    ("cam_w", "38.2", "mm", False, "Camera plateau width (Apple drawing)"),
    ("cam_h", "36.9", "mm", False, "Camera plateau height (Apple drawing)"),
    ("cam_t", "2.05", "mm", False, "Camera plateau proud of back (Apple drawing)"),
    ("cam_inset", "4.7", "mm", False, "Plateau inset from top and side edge (Apple drawing)"),
    ("lens_d", "16.2", "mm", False, "Lens ring diameter (Apple drawing)"),
    ("flash_d", "6.92", "mm", False, "Flash window diameter (Apple drawing)"),
    ("magsafe_y", "phone_h / 2", "mm", False, "MagSafe ring centre from phone top edge"),
    # --- Chargers and AirPods ---
    ("puck_d", "55.4", "mm", True, "MagSafe charger diameter (ChargerLab teardown)"),
    ("puck_t", "4.5", "mm", True, "MagSafe charger thickness (ChargerLab teardown)"),
    ("watch_d", "27.5", "mm", True, "Apple Watch charger puck diameter"),
    ("watch_t", "7", "mm", True, "Apple Watch charger puck thickness"),
    ("watch_case_w", "39", "mm", False, "Apple Watch Series 10 46 mm case width (Apple tech specs)"),
    ("pods_w", "60.6", "mm", True, "AirPods Pro 2 USB-C case width (Apple tech specs)"),
    ("pods_t", "21.7", "mm", True, "AirPods Pro 2 USB-C case depth (Apple tech specs)"),
    ("pods_h", "45.2", "mm", True, "AirPods Pro 2 USB-C case height (Apple tech specs)"),
    ("plug_tip", "6.65", "mm", False, "USB-C plug metal tip length (USB-IF spec)"),
    ("plug_w", "12.35", "mm", False, "USB-C plug overmould width (USB-IF spec max)"),
    ("plug_t", "6.5", "mm", False, "USB-C plug overmould thickness (USB-IF spec max)"),
    ("plug_l", "plug_tip + 14", "mm", False, "Whole plug length: tip + 14 mm overmould"),
    ("cable_d", "4.6", "mm", False, "Charger cable diameter"),
    # --- Fits and general ---
    ("clearance", "0.5", "mm", True, "Loose gap per side (phone, AirPods, plate)"),
    ("fit", "0.15", "mm", True, "Press-fit gap per side (pucks, plug)"),
    ("wall", "4", "mm", True, "Minimum wall thickness"),
    ("fillet_r", "2", "mm", False, "Small edge fillet (pad rims, chin rest)"),
    ("soft_r", "3", "mm", True, "Soft outer edge round and blend into base (post, cradle, base, hub)"),
    ("tower_blend_r", "8", "mm", False, "Blend where the watch post and AirPods cradle rise out of the base"),
    ("base_edge_r", "10", "mm", False, "Big round on the base top edge"),
    ("foot_d", "10", "mm", False, "Rubber foot diameter"),
    ("foot_t", "3", "mm", False, "Rubber foot thickness"),
    ("foot_gap", "1", "mm", False, "How far feet stand proud of the base"),
    ("cable_w", "cable_d + 2 * clearance", "mm", False, "Cable channel width and depth"),
    ("cable_g", "cable_d + clearance", "mm", False, "Open groove width in pad, stem and post"),
    ("bend_r", "3 * cable_d", "mm", False, "Minimum cable bend radius"),
    # --- Base (pill slab, steel plate inside) ---
    ("base_l", "220", "mm", True, "Base length (X)"),
    ("base_w", "100", "mm", True, "Base depth (Y)"),
    ("base_t", "30", "mm", True, "Base height (thick slab: AirPods sit in a low tray, neck grows out of it)"),
    ("base_r", "base_w / 2", "mm", False, "End radius: full round gives the pill shape"),
    ("base_chamfer", "3", "mm", False, "Bottom chamfer: shadow line so the base floats"),
    ("plate_l", "70", "mm", False, "Steel weight plate length"),
    ("plate_w", "34", "mm", False, "Steel weight plate width"),
    ("plate_t", "12", "mm", True, "Steel weight plate thickness (about 224 g)"),
    ("plate_y", "-25", "mm", False, "Plate centre Y (front half, clear of cables)"),
    ("plate_skin", "base_t - plate_t - clearance", "mm", False, "Base material above plate pocket"),
    # --- Floating MagSafe pad and stem ---
    ("pad_tilt", "15", "deg", True, "Pad lean back from vertical"),
    ("float_gap", "30", "mm", True, "Extra lift so the portrait phone floats"),
    ("stem_w", "26", "mm", False, "Stem width at the pad (X)"),
    ("stem_w_foot", "40", "mm", False, "Stem width at the base (taper for strength)"),
    ("stem_t", "16", "mm", False, "Stem thickness (behind the pad back plane)"),
    ("stem_r", "stem_t / 3", "mm", False, "Round on the 4 long stem edges"),
    ("foot_blend_r", "12", "mm", False, "Fillet where the stem flows into the base"),
    ("web_r", "60", "mm", True, "Radius of the sweeping web from base to stem front"),
    ("web_w", "22", "mm", False, "Web width (narrower than the stem so it clears the AirPods cradle)"),
    ("stem_y", "10", "mm", False, "Y of stem front face at base top (pad back plane starts here)"),
    ("pad_skin", "3", "mm", False, "Pad material behind the puck"),
    ("pad_d", "puck_d + 2 * wall", "mm", False, "Pad diameter"),
    ("pad_t", "puck_t + pad_skin", "mm", False, "Pad thickness"),
    ("hub_d", "pad_d - 2 * wall", "mm", False, "Collar disc behind the pad that the stem grows from"),
    ("hub_back_r", "6", "mm", False, "Big round on the collar back edge (makes it a soft cone)"),
    ("hub_t", "stem_t", "mm", False, "Hub depth behind the pad (flush with stem back)"),
    ("puck_pocket_d", "puck_d + 2 * fit", "mm", False, "Pocket for MagSafe puck (press fit)"),
    ("pad_z", "phone_h / 2 + base_t + float_gap", "mm", False, "Pad centre height above table"),
    ("pad_y", "stem_y + (pad_z - base_t) * tan(pad_tilt)", "mm", False, "Pad back-face centre Y"),
    ("stem_len", "(pad_z - base_t) / cos(pad_tilt)", "mm", False, "Stem front edge length, base top to pad centre"),
    # --- Watch post (chin rest) ---
    ("pods_x", "55", "mm", True, "AirPods cradle centre X (right)"),
    ("watch_x", "-pods_x", "mm", False, "Watch post centre X (left, mirrors cradle)"),
    ("front_y", "-15", "mm", False, "Y of watch post and AirPods cradle centres"),
    ("watch_z", "60", "mm", True, "Watch puck centre height above table"),
    ("post_d", "watch_d + 2 * wall", "mm", False, "Watch post diameter"),
    ("post_h", "watch_z + watch_d / 2 + wall", "mm", False, "Watch post top height above table"),
    ("watch_pocket_d", "watch_d + 2 * fit", "mm", False, "Pocket for watch puck (press fit)"),
    ("chin_z", "watch_z - watch_case_w / 2", "mm", False, "Chin rest top: watch case sits here"),
    ("chin_d", "8", "mm", False, "Chin rest reach out of the post front"),
    ("chin_t", "wall", "mm", False, "Chin rest lip thickness (earlier fix: not thinner than wall)"),
    ("chin_w", "22", "mm", False, "Chin rest width (X)"),
    ("watch_face_y", "front_y - post_d / 2 + 1.5", "mm", False, "Y of the watch puck face (plane for pocket and chin)"),
    # --- AirPods cradle ---
    ("pods_well_d", "15", "mm", True, "Depth the AirPods case sits in the cradle"),
    ("pods_floor_z", "plug_l - plug_tip + bend_r + cable_d / 2", "mm", False, "Cradle floor height (earlier fix: room for plug + bend)"),
    ("pods_top_z", "pods_floor_z + pods_well_d", "mm", False, "Cradle top height above table"),
    ("well_l", "pods_w + 2 * clearance", "mm", False, "AirPods well length"),
    ("well_t", "pods_t + 2 * clearance", "mm", False, "AirPods well depth (Y)"),
    ("cradle_l", "well_l + 2 * wall", "mm", False, "Cradle outer length"),
    ("cradle_t", "well_t + 2 * wall", "mm", False, "Cradle outer depth (Y)"),
    ("plug_hole_w", "plug_w + 2 * fit", "mm", False, "Plug shaft width"),
    ("plug_hole_t", "plug_t + 2 * fit", "mm", False, "Plug shaft thickness"),
    # --- Cables and feet ---
    ("chan_y", "25", "mm", False, "Y of the rear cable channel under the base"),
    ("w_hole_z", "watch_z - watch_pocket_d / 2 + plug_hole_t / 2", "mm", False, "Watch cable hole centre height (at pocket bottom rim)"),
    ("mag_hole_r", "puck_pocket_d / 2 - plug_hole_t / 2", "mm", False, "MagSafe cable hole centre below pad centre (at pocket rim)"),
    ("w_hole_y", "front_y + post_d / 2 + plug_hole_w / 2", "mm", False, "Watch cable drop hole centre Y (just behind post)"),
    ("s_hole_y", "stem_y + stem_t / cos(pad_tilt) + soft_r + plug_hole_w / 2", "mm", False, "MagSafe cable drop hole centre Y (just behind the stem, in its curved foot)"),
    ("relief_h", "pods_floor_z - (plug_l - plug_tip)", "mm", False, "Height of cable bend pocket under the AirPods plug"),
    ("exit_w", "3 * cable_d + 4 * clearance", "mm", False, "Back exit width (3 cables side by side)"),
    ("exit_h", "cable_w", "mm", False, "Back exit height"),
    ("foot_x", "base_l / 2 - 30", "mm", False, "Foot centre X (both sides)"),
    ("foot_y", "base_w / 2 - 20", "mm", False, "Foot centre Y (front and back)"),
    ("foot_pocket", "foot_t - foot_gap", "mm", False, "Foot pocket depth"),
    # --- Checks (must stay above 0) ---
    ("cam_gap", "magsafe_y - pad_d / 2 - cam_inset - cam_h", "mm", False, "CHECK > 0: camera plateau clears pad"),
    ("portrait_gap", "pad_z - phone_h / 2 * cos(pad_tilt) - base_t", "mm", False, "CHECK > 0: portrait phone above base"),
    ("land_gap", "pad_z - phone_w / 2 * cos(pad_tilt) - post_h", "mm", False, "CHECK > 0: landscape phone above watch post"),
    ("land_gap_pods", "pad_z - phone_w / 2 * cos(pad_tilt) - pods_floor_z - pods_h", "mm", False, "CHECK > 0: landscape phone above AirPods"),
]


def evaluate():
    """Evaluate all expressions in order. Angles in deg become radians for trig."""
    env = {}
    units = {}
    for name, expr, unit, _, _ in PARAMS:
        units[name] = unit
    ns = {
        "tan": lambda a: math.tan(math.radians(a)),
        "cos": lambda a: math.cos(math.radians(a)),
        "sin": lambda a: math.sin(math.radians(a)),
    }
    for name, expr, unit, _, _ in PARAMS:
        env[name] = eval(expr, ns, env)
    return env


if __name__ == "__main__":
    v = evaluate()
    print(len(PARAMS), "parameters")
    for n, e, u, s, c in PARAMS:
        if not e.replace(".", "").replace("-", "").isdigit():
            print(f"{n:16s} = {e:45s} -> {v[n]:.3f} {u}")
