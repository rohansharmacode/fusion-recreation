"""PhoneStandParameters: creates or updates the user parameters for the
floating-pad 3-in-1 dock (iPhone 16 Pro, Apple Watch, AirPods Pro 2 USB-C).

Run in Fusion: UTILITIES > ADD-INS > Scripts and Add-Ins > PhoneStandParameters > Run.
Safe to run again: it updates expressions that exist and adds the rest.
Generated from params_model.py. Do not edit the PARAMS list by hand.
"""
import math
import traceback

import adsk.core
import adsk.fusion

# (name, expression, unit, starred, comment), in dependency order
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

# Parameters this design no longer uses (wedge design; simplified underside wiring)
OLD = ['view_angle', 'lip_h', 'ledge_z', 'rest_margin', 'bay_w', 'slot_w', 'case_t', 'chan_y', 'w_hole_y', 's_hole_y', 'exit_w', 'exit_h', 'plate_l', 'plate_w', 'plate_t', 'plate_y', 'plate_top', 'bend_h', 'chan_w', 'plate_skin', 'relief_h', 'cable_w']

# Values this script expects Fusion to compute (mm or deg)
EXPECTED = {'base_cham': 3,
 'base_chamfer': 3,
 'base_h': 22,
 'base_l': 220,
 'base_r': 50.0,
 'base_t': 22,
 'base_w': 100,
 'bend_r': 13.8,
 'bezel': 2.44,
 'cable_d': 4.6,
 'cable_g': 5.1,
 'cam_gap': 1.505,
 'cam_h': 36.9,
 'cam_in': 4.7,
 'cam_inset': 4.7,
 'cam_t': 2.05,
 'cam_w': 38.2,
 'chin_d': 8,
 'chin_t': 4,
 'chin_w': 22,
 'chin_z': 40.5,
 'clearance': 0.5,
 'cradle_h': 45.1,
 'cradle_l': 69.6,
 'cradle_t': 30.7,
 'cradle_w': 30.7,
 'fillet_r': 2,
 'fit': 0.15,
 'flash_d': 6.92,
 'float_gap': 30,
 'foot_blend_r': 8,
 'foot_d': 10,
 'foot_depth': 2,
 'foot_gap': 1,
 'foot_pocket': 2,
 'foot_t': 3,
 'foot_up': 1,
 'foot_x': 80.0,
 'foot_y': 30.0,
 'front_y': -15,
 'gap': 0.5,
 'groove_w': 5.1,
 'hub_d': 38.04,
 'hub_t': 12,
 'land_gap': 14.5473,
 'land_gap_pods': 16.9973,
 'lens_d': 16.2,
 'lift': 30,
 'mag_d': 55.4,
 'mag_hole_r': 24.45,
 'mag_t': 4.5,
 'mag_y': 74.805,
 'magsafe_y': 74.805,
 'pad_back': 3,
 'pad_d': 63.4,
 'pad_hole_r': 24.45,
 'pad_pocket': 55.7,
 'pad_skin': 3,
 'pad_t': 7.5,
 'pad_tilt': 15,
 'pad_y': 38.082415,
 'pad_z': 126.805,
 'phone_corner_r': 12.8,
 'phone_edge': 2.3,
 'phone_edge_r': 2.3,
 'phone_h': 149.61,
 'phone_r': 12.8,
 'phone_t': 8.25,
 'phone_w': 71.45,
 'plug_hole_t': 6.8,
 'plug_hole_w': 12.65,
 'plug_l': 20.65,
 'plug_t': 6.5,
 'plug_tip': 6.65,
 'plug_w': 12.35,
 'pods_floor_z': 30.1,
 'pods_gap': 16.9973,
 'pods_h': 45.2,
 'pods_t': 21.7,
 'pods_top_z': 45.1,
 'pods_w': 60.6,
 'pods_well_d': 15,
 'pods_x': 55,
 'port_gap': 32.548919,
 'portrait_gap': 32.548919,
 'post_d': 35.5,
 'post_face': -31.25,
 'post_h': 77.75,
 'post_pocket': 27.8,
 'puck_d': 55.4,
 'puck_pocket_d': 55.7,
 'puck_t': 4.5,
 'r_small': 2,
 'r_soft': 3,
 'soft_r': 3,
 'stem_base': 32,
 'stem_blend': 8,
 'stem_len': 108.50212,
 'stem_r': 4.0,
 'stem_t': 12,
 'stem_top': 22,
 'stem_w': 22,
 'stem_w_foot': 32,
 'stem_y': 10,
 'tilt': 15,
 'usb_t': 6.8,
 'usb_w': 12.65,
 'w_hole_z': 49.5,
 'wall': 4,
 'watch_case_w': 39,
 'watch_d': 27.5,
 'watch_face_y': -31.25,
 'watch_hole_z': 49.5,
 'watch_pocket_d': 27.8,
 'watch_t': 7,
 'watch_w': 39,
 'watch_x': -55,
 'watch_z': 60,
 'well_depth': 15,
 'well_l': 61.6,
 'well_t': 22.7,
 'well_w': 22.7,
 'well_z': 30.1}


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox("Open a design first (DESIGN workspace).")
            return
        if design.designType != adsk.fusion.DesignTypes.ParametricDesignType:
            ui.messageBox("Turn on Capture Design History first (right-click the top of the browser).")
            return
        ups = design.userParameters
        added, updated = 0, 0
        for name, expr, unit, star, comment in PARAMS:
            p = ups.itemByName(name)
            if p is None:
                p = ups.add(name, adsk.core.ValueInput.createByString(expr), unit, comment)
                added += 1
            else:
                if p.expression != expr:
                    p.expression = expr
                    updated += 1
                p.comment = comment
            p.isFavorite = star

        removed, kept = [], []
        for name in OLD:
            p = ups.itemByName(name)
            if p is None:
                continue
            try:
                if p.deleteMe():
                    removed.append(name)
                else:
                    kept.append(name)
            except Exception:
                kept.append(name)

        bad = []
        for name, expr, unit, star, comment in PARAMS:
            p = ups.itemByName(name)
            if unit == "mm":
                got = p.value * 10.0
            elif unit == "deg":
                got = math.degrees(p.value)
            else:
                got = p.value
            if abs(got - EXPECTED[name]) > 1e-4:
                bad.append("%s: Fusion %.4f, expected %.4f" % (name, got, EXPECTED[name]))

        checks = [n for n in ("cam_gap", "port_gap", "land_gap", "pods_gap")
                  if ups.itemByName(n).value <= 0]

        msg = "Added %d, updated %d (total %d parameters)." % (added, updated, len(PARAMS))
        if removed:
            msg += "\nRemoved old: " + ", ".join(removed)
        if kept:
            msg += "\nOld still used by features (delete by hand later): " + ", ".join(kept)
        msg += "\n\n" + ("All derived values match." if not bad else "MISMATCH:\n" + "\n".join(bad))
        if checks:
            msg += "\n\nCHECK FAILED (must be > 0): " + ", ".join(checks)
        ui.messageBox(msg, "PhoneStandParameters")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))
