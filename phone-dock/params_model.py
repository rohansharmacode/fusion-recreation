"""Single source of truth for the floating-pad dock parameters.

Each entry: (name, expression, unit, starred, comment).
Expressions use Fusion syntax. The same list feeds PhoneStandParameters.py
(copied in) and the render generator. Lengths in mm, angles in deg.
"""
import math

PARAMS = [('phone_h', '149.61', 'mm', True, 'Phone height'),
 ('phone_w', '71.45', 'mm', True, 'Phone width'),
 ('phone_t', '8.25', 'mm', True, 'Phone thickness'),
 ('phone_r', '12.8', 'mm', False, 'Phone corner radius'),
 ('phone_edge', '2.3', 'mm', False, 'Phone edge radius'),
 ('bezel', '2.44', 'mm', False, 'Screen border'),
 ('cam_w', '38.2', 'mm', False, 'Camera bump width'),
 ('cam_h', '36.9', 'mm', False, 'Camera bump height'),
 ('cam_t', '2.05', 'mm', False, 'Camera bump thickness'),
 ('cam_in', '4.7', 'mm', False, 'Camera bump inset from phone edge'),
 ('lens_d', '16.2', 'mm', False, 'Camera lens diameter'),
 ('flash_d', '6.92', 'mm', False, 'Flash diameter'),
 ('mag_y', 'phone_h / 2', 'mm', False, 'Phone magnet centre from top edge'),
 ('mag_d', '55.4', 'mm', True, 'MagSafe charger diameter'),
 ('mag_t', '4.5', 'mm', True, 'MagSafe charger thickness'),
 ('watch_d', '27.5', 'mm', True, 'Watch charger diameter'),
 ('watch_t', '7', 'mm', True, 'Watch charger thickness'),
 ('watch_w', '39', 'mm', False, 'Watch case width'),
 ('pods_w', '60.6', 'mm', True, 'AirPods case width'),
 ('pods_t', '21.7', 'mm', True, 'AirPods case depth'),
 ('pods_h', '45.2', 'mm', True, 'AirPods case height'),
 ('plug_tip', '6.65', 'mm', False, 'USB-C plug tip length'),
 ('plug_w', '12.35', 'mm', False, 'USB-C plug width'),
 ('plug_t', '6.5', 'mm', False, 'USB-C plug thickness'),
 ('plug_l', 'plug_tip + 14', 'mm', False, 'USB-C plug total length'),
 ('cable_d', '4.6', 'mm', False, 'Cable diameter'),
 ('gap', '0.5', 'mm', True, 'Loose gap each side'),
 ('fit', '0.15', 'mm', True, 'Tight press-fit gap each side'),
 ('wall', '4', 'mm', True, 'Minimum wall thickness'),
 ('r_small', '2', 'mm', False, 'Small edge round'),
 ('r_soft', '3', 'mm', True, 'Soft edge round'),
 ('foot_d', '10', 'mm', False, 'Rubber foot diameter'),
 ('foot_t', '3', 'mm', False, 'Rubber foot thickness'),
 ('foot_up', '1', 'mm', False, 'How far feet stick out'),
 ('groove_w', 'cable_d + gap', 'mm', False, 'Cable groove width'),
 ('bend_r', '3 * cable_d', 'mm', False, 'Smallest cable bend'),
 ('base_l', '220', 'mm', True, 'Base length'),
 ('base_w', '100', 'mm', True, 'Base depth'),
 ('base_h', '22', 'mm', True, 'Base height'),
 ('base_r', 'base_w / 2', 'mm', False, 'Base end radius'),
 ('base_cham', '3', 'mm', False, 'Base bottom chamfer'),
 ('tilt', '15', 'deg', True, 'Pad lean back angle'),
 ('lift', '30', 'mm', True, 'Extra lift so the phone floats'),
 ('stem_top', '22', 'mm', False, 'Stem width at the pad'),
 ('stem_base', '32', 'mm', False, 'Stem width at the base'),
 ('stem_t', '12', 'mm', False, 'Stem thickness'),
 ('stem_r', 'stem_t / 3', 'mm', False, 'Stem edge round'),
 ('stem_blend', '8', 'mm', False, 'Round where stem meets base'),
 ('stem_y', '10', 'mm', False, 'Stem position front to back'),
 ('pad_back', '3', 'mm', False, 'Pad material behind the charger'),
 ('pad_d', 'mag_d + 2 * wall', 'mm', False, 'Pad diameter'),
 ('pad_t', 'mag_t + pad_back', 'mm', False, 'Pad thickness'),
 ('hub_d', 'pad_d * 0.6', 'mm', False, 'Hub diameter behind the pad'),
 ('hub_t', 'stem_t', 'mm', False, 'Hub depth behind the pad'),
 ('pad_pocket', 'mag_d + 2 * fit', 'mm', False, 'MagSafe pocket diameter'),
 ('pad_z', 'phone_h / 2 + base_h + lift', 'mm', False, 'Pad centre height'),
 ('pad_y', 'stem_y + (pad_z - base_h) * tan(tilt)', 'mm', False, 'Pad centre front to back'),
 ('stem_len', '(pad_z - base_h) / cos(tilt)', 'mm', False, 'Stem length'),
 ('pods_x', '55', 'mm', True, 'AirPods cradle position'),
 ('watch_x', '-pods_x', 'mm', False, 'Watch post position'),
 ('front_y', '-15', 'mm', False, 'Post and cradle position front to back'),
 ('watch_z', '60', 'mm', True, 'Watch charger height'),
 ('post_d', 'watch_d + 2 * wall', 'mm', False, 'Watch post diameter'),
 ('post_h', 'watch_z + watch_d / 2 + wall', 'mm', False, 'Watch post height'),
 ('post_pocket', 'watch_d + 2 * fit', 'mm', False, 'Watch charger pocket diameter'),
 ('chin_z', 'watch_z - watch_w / 2', 'mm', False, 'Chin rest height'),
 ('chin_d', '8', 'mm', False, 'Chin rest depth'),
 ('chin_t', 'wall', 'mm', False, 'Chin rest thickness'),
 ('chin_w', '22', 'mm', False, 'Chin rest width'),
 ('post_face', 'front_y - post_d / 2 + 1.5', 'mm', False, 'Watch pocket face position'),
 ('well_depth', '15', 'mm', True, 'AirPods well depth'),
 ('well_z', 'plug_l - plug_tip + bend_r + cable_d / 2', 'mm', False, 'AirPods well floor height'),
 ('cradle_h', 'well_z + well_depth', 'mm', False, 'AirPods cradle height'),
 ('well_l', 'pods_w + 2 * gap', 'mm', False, 'AirPods well length'),
 ('well_w', 'pods_t + 2 * gap', 'mm', False, 'AirPods well width'),
 ('cradle_l', 'well_l + 2 * wall', 'mm', False, 'AirPods cradle length'),
 ('cradle_w', 'well_w + 2 * wall', 'mm', False, 'AirPods cradle width'),
 ('usb_w', 'plug_w + 2 * fit', 'mm', False, 'Cable hole width'),
 ('usb_t', 'plug_t + 2 * fit', 'mm', False, 'Cable hole height'),
 ('watch_hole_z', 'watch_z - post_pocket / 2 + usb_t / 2', 'mm', False, 'Watch cable hole height'),
 ('pad_hole_r', 'pad_pocket / 2 - usb_t / 2', 'mm', False, 'MagSafe cable hole position'),
 ('foot_x', 'base_l / 2 - 30', 'mm', False, 'Foot position side to side'),
 ('foot_y', 'base_w / 2 - 20', 'mm', False, 'Foot position front to back'),
 ('foot_depth', 'foot_t - foot_up', 'mm', False, 'Foot pocket depth'),
 ('cam_gap', 'mag_y - pad_d / 2 - cam_in - cam_h', 'mm', False, 'Check: camera clears pad'),
 ('port_gap', 'pad_z - phone_h / 2 * cos(tilt) - base_h', 'mm', False, 'Check: upright phone clears base'),
 ('land_gap', 'pad_z - phone_w / 2 * cos(tilt) - post_h', 'mm', False, 'Check: sideways phone clears watch post'),
 ('pods_gap', 'pad_z - phone_w / 2 * cos(tilt) - well_z - pods_h', 'mm', False, 'Check: sideways phone clears AirPods')]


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
