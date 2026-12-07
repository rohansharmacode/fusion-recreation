"""Single source of truth for the floating-pad dock parameters.

Each entry: (name, expression, unit, starred, comment).
Expressions use Fusion syntax. The same list feeds PhoneStandParameters.py
(copied in) and the render generator. Lengths in mm, angles in deg.
"""
import math

PARAMS = [('phone_h', '149.61', 'mm', True, 'iPhone 16 Pro height (Apple drawing)'),
 ('phone_w', '71.45', 'mm', True, 'iPhone 16 Pro width (Apple drawing)'),
 ('phone_t', '8.25', 'mm', True, 'iPhone 16 Pro thickness (Apple drawing)'),
 ('phone_r', '12.8', 'mm', False, 'Phone plan corner radius (Apple drawing)'),
 ('phone_edge', '2.3', 'mm', False, 'Phone side edge radius (Apple drawing)'),
 ('bezel', '2.44', 'mm', False, 'Screen black border (Apple drawing)'),
 ('cam_w', '38.2', 'mm', False, 'Camera plateau width (Apple drawing)'),
 ('cam_h', '36.9', 'mm', False, 'Camera plateau height (Apple drawing)'),
 ('cam_t', '2.05', 'mm', False, 'Camera plateau proud of back (Apple drawing)'),
 ('cam_in', '4.7', 'mm', False, 'Plateau inset from top and side edge (Apple drawing)'),
 ('lens_d', '16.2', 'mm', False, 'Lens ring diameter (Apple drawing)'),
 ('flash_d', '6.92', 'mm', False, 'Flash window diameter (Apple drawing)'),
 ('mag_y', 'phone_h / 2', 'mm', False, 'MagSafe ring centre from phone top edge'),
 ('mag_d', '55.4', 'mm', True, 'MagSafe charger diameter (ChargerLab teardown)'),
 ('mag_t', '4.5', 'mm', True, 'MagSafe charger thickness (ChargerLab teardown)'),
 ('watch_d', '27.5', 'mm', True, 'Apple Watch charger puck diameter'),
 ('watch_t', '7', 'mm', True, 'Apple Watch charger puck thickness'),
 ('watch_w', '39', 'mm', False, 'Apple Watch Series 10 46 mm case width (Apple tech specs)'),
 ('pods_w', '60.6', 'mm', True, 'AirPods Pro 2 USB-C case width (Apple tech specs)'),
 ('pods_t', '21.7', 'mm', True, 'AirPods Pro 2 USB-C case depth (Apple tech specs)'),
 ('pods_h', '45.2', 'mm', True, 'AirPods Pro 2 USB-C case height (Apple tech specs)'),
 ('plug_tip', '6.65', 'mm', False, 'USB-C plug metal tip length (USB-IF spec)'),
 ('plug_w', '12.35', 'mm', False, 'USB-C plug overmould width (USB-IF spec max)'),
 ('plug_t', '6.5', 'mm', False, 'USB-C plug overmould thickness (USB-IF spec max)'),
 ('plug_l', 'plug_tip + 14', 'mm', False, 'Whole plug length: tip + 14 mm overmould'),
 ('cable_d', '4.6', 'mm', False, 'Charger cable diameter'),
 ('gap', '0.5', 'mm', True, 'Loose gap per side (phone, AirPods, plate)'),
 ('fit', '0.15', 'mm', True, 'Press-fit gap per side (pucks, plug)'),
 ('wall', '4', 'mm', True, 'Minimum wall thickness'),
 ('r_small', '2', 'mm', False, 'Small edge fillet (pad rims, chin rest)'),
 ('r_soft', '3', 'mm', True, 'Soft outer edge round and blend into base (post, cradle, base, hub)'),
 ('foot_d', '10', 'mm', False, 'Rubber foot diameter'),
 ('foot_t', '3', 'mm', False, 'Rubber foot thickness'),
 ('foot_up', '1', 'mm', False, 'How far feet stand proud of the base'),
 ('chan_w', 'cable_d + 2 * gap', 'mm', False, 'Cable channel width and depth'),
 ('groove_w', 'cable_d + gap', 'mm', False, 'Open groove width in pad, stem and post'),
 ('bend_r', '3 * cable_d', 'mm', False, 'Minimum cable bend radius'),
 ('base_l', '220', 'mm', True, 'Base length (X)'),
 ('base_w', '100', 'mm', True, 'Base depth (Y)'),
 ('base_h', '22', 'mm', True, 'Base height'),
 ('base_r', 'base_w / 2', 'mm', False, 'End radius: full round gives the pill shape'),
 ('base_cham', '3', 'mm', False, 'Bottom chamfer: shadow line so the base floats'),
 ('plate_l', '70', 'mm', False, 'Steel weight plate length'),
 ('plate_w', '34', 'mm', False, 'Steel weight plate width'),
 ('plate_t', '12', 'mm', True, 'Steel weight plate thickness (about 224 g)'),
 ('plate_y', '-25', 'mm', False, 'Plate centre Y (front half, clear of cables)'),
 ('plate_top', 'base_h - plate_t - gap', 'mm', False, 'Base material above plate pocket'),
 ('tilt', '15', 'deg', True, 'Pad lean back from vertical'),
 ('lift', '30', 'mm', True, 'Extra lift so the portrait phone floats'),
 ('stem_top', '22', 'mm', False, 'Stem width at the pad (X)'),
 ('stem_base', '32', 'mm', False, 'Stem width at the base (taper for strength)'),
 ('stem_t', '12', 'mm', False, 'Stem thickness (behind the pad back plane)'),
 ('stem_r', 'stem_t / 3', 'mm', False, 'Round on the 4 long stem edges'),
 ('stem_blend', '8', 'mm', False, 'Fillet where the stem flows into the base'),
 ('stem_y', '10', 'mm', False, 'Y of stem front face at base top (pad back plane starts here)'),
 ('pad_back', '3', 'mm', False, 'Pad material behind the puck'),
 ('pad_d', 'mag_d + 2 * wall', 'mm', False, 'Pad diameter'),
 ('pad_t', 'mag_t + pad_back', 'mm', False, 'Pad thickness'),
 ('hub_d', 'pad_d * 0.6', 'mm', False, 'Round hub behind the pad that the stem grows from'),
 ('hub_t', 'stem_t', 'mm', False, 'Hub depth behind the pad (flush with stem back)'),
 ('pad_pocket', 'mag_d + 2 * fit', 'mm', False, 'Pocket for MagSafe puck (press fit)'),
 ('pad_z', 'phone_h / 2 + base_h + lift', 'mm', False, 'Pad centre height above table'),
 ('pad_y', 'stem_y + (pad_z - base_h) * tan(tilt)', 'mm', False, 'Pad back-face centre Y'),
 ('stem_len', '(pad_z - base_h) / cos(tilt)', 'mm', False, 'Stem front edge length, base top to pad centre'),
 ('pods_x', '55', 'mm', True, 'AirPods cradle centre X (right)'),
 ('watch_x', '-pods_x', 'mm', False, 'Watch post centre X (left, mirrors cradle)'),
 ('front_y', '-15', 'mm', False, 'Y of watch post and AirPods cradle centres'),
 ('watch_z', '60', 'mm', True, 'Watch puck centre height above table'),
 ('post_d', 'watch_d + 2 * wall', 'mm', False, 'Watch post diameter'),
 ('post_h', 'watch_z + watch_d / 2 + wall', 'mm', False, 'Watch post top height above table'),
 ('post_pocket', 'watch_d + 2 * fit', 'mm', False, 'Pocket for watch puck (press fit)'),
 ('chin_z', 'watch_z - watch_w / 2', 'mm', False, 'Chin rest top: watch case sits here'),
 ('chin_d', '8', 'mm', False, 'Chin rest reach out of the post front'),
 ('chin_t', 'wall', 'mm', False, 'Chin rest lip thickness (earlier fix: not thinner than wall)'),
 ('chin_w', '22', 'mm', False, 'Chin rest width (X)'),
 ('post_face', 'front_y - post_d / 2 + 1.5', 'mm', False, 'Y of the watch puck face (plane for pocket and chin)'),
 ('well_depth', '15', 'mm', True, 'Depth the AirPods case sits in the cradle'),
 ('well_z', 'plug_l - plug_tip + bend_r + cable_d / 2', 'mm', False, 'Cradle floor height (earlier fix: room for plug + bend)'),
 ('cradle_h', 'well_z + well_depth', 'mm', False, 'Cradle top height above table'),
 ('well_l', 'pods_w + 2 * gap', 'mm', False, 'AirPods well length'),
 ('well_w', 'pods_t + 2 * gap', 'mm', False, 'AirPods well depth (Y)'),
 ('cradle_l', 'well_l + 2 * wall', 'mm', False, 'Cradle outer length'),
 ('cradle_w', 'well_w + 2 * wall', 'mm', False, 'Cradle outer depth (Y)'),
 ('usb_w', 'plug_w + 2 * fit', 'mm', False, 'Plug shaft width'),
 ('usb_t', 'plug_t + 2 * fit', 'mm', False, 'Plug shaft thickness'),
 ('watch_hole_z', 'watch_z - post_pocket / 2 + usb_t / 2', 'mm', False, 'Watch cable hole centre height (at pocket bottom rim)'),
 ('pad_hole_r', 'pad_pocket / 2 - usb_t / 2', 'mm', False, 'MagSafe cable hole centre below pad centre (at pocket rim)'),
 ('bend_h', 'well_z - (plug_l - plug_tip)', 'mm', False, 'Height of cable bend pocket under the AirPods plug'),
 ('foot_x', 'base_l / 2 - 30', 'mm', False, 'Foot centre X (both sides)'),
 ('foot_y', 'base_w / 2 - 20', 'mm', False, 'Foot centre Y (front and back)'),
 ('foot_depth', 'foot_t - foot_up', 'mm', False, 'Foot pocket depth'),
 ('cam_gap', 'mag_y - pad_d / 2 - cam_in - cam_h', 'mm', False, 'CHECK > 0: camera plateau clears pad'),
 ('port_gap', 'pad_z - phone_h / 2 * cos(tilt) - base_h', 'mm', False, 'CHECK > 0: portrait phone above base'),
 ('land_gap', 'pad_z - phone_w / 2 * cos(tilt) - post_h', 'mm', False, 'CHECK > 0: landscape phone above watch post'),
 ('pods_gap', 'pad_z - phone_w / 2 * cos(tilt) - well_z - pods_h', 'mm', False, 'CHECK > 0: landscape phone above AirPods')]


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
    # old names as aliases, so the older render/booklet generators keep working
    try:
        from rename_map import RENAME
    except ImportError:
        import os, sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from rename_map import RENAME
    for old, new in RENAME.items():
        env.setdefault(old, env[new])
    return env


if __name__ == "__main__":
    v = evaluate()
    print(len(PARAMS), "parameters")
    for n, e, u, s, c in PARAMS:
        if not e.replace(".", "").replace("-", "").isdigit():
            print(f"{n:16s} = {e:45s} -> {v[n]:.3f} {u}")
