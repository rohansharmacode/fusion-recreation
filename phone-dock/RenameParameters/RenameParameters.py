"""RenameParameters: renames the dock's user parameters to the simpler names.
Fusion updates every dimension and feature that uses a renamed parameter, so nothing breaks.
Run ONCE in your existing design (UTILITIES > Scripts and Add-Ins > RenameParameters > Run arrow).
Then run PhoneStandParameters: it should say Added 0, updated 0, removes 5 unused, All derived values match.
"""
import traceback
import adsk.core
import adsk.fusion

RENAME = {'phone_corner_r': 'phone_r',
 'phone_edge_r': 'phone_edge',
 'cam_inset': 'cam_in',
 'magsafe_y': 'mag_y',
 'puck_d': 'mag_d',
 'puck_t': 'mag_t',
 'watch_case_w': 'watch_w',
 'clearance': 'gap',
 'fillet_r': 'r_small',
 'soft_r': 'r_soft',
 'foot_gap': 'foot_up',
 'cable_w': 'chan_w',
 'cable_g': 'groove_w',
 'base_t': 'base_h',
 'base_chamfer': 'base_cham',
 'plate_skin': 'plate_top',
 'pad_tilt': 'tilt',
 'float_gap': 'lift',
 'stem_w': 'stem_top',
 'stem_w_foot': 'stem_base',
 'foot_blend_r': 'stem_blend',
 'pad_skin': 'pad_back',
 'puck_pocket_d': 'pad_pocket',
 'watch_pocket_d': 'post_pocket',
 'watch_face_y': 'post_face',
 'pods_well_d': 'well_depth',
 'pods_floor_z': 'well_z',
 'pods_top_z': 'cradle_h',
 'well_t': 'well_w',
 'cradle_t': 'cradle_w',
 'plug_hole_w': 'usb_w',
 'plug_hole_t': 'usb_t',
 'w_hole_z': 'watch_hole_z',
 'mag_hole_r': 'pad_hole_r',
 'relief_h': 'bend_h',
 'foot_pocket': 'foot_depth',
 'portrait_gap': 'port_gap',
 'land_gap_pods': 'pods_gap'}


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        ups = design.userParameters
        done, missing, failed = [], [], []
        for old, new in RENAME.items():
            p = ups.itemByName(old)
            if p is None:
                if ups.itemByName(new) is None:
                    missing.append(old)
                continue
            try:
                p.name = new
                done.append(new)
            except Exception:
                failed.append(old)
        msg = "Renamed %d of %d." % (len(done), len(RENAME))
        if missing:
            msg += "\nNot found: " + ", ".join(missing)
        if failed:
            msg += "\nCould not rename (rename by hand in Change Parameters): " + ", ".join(failed)
        ui.messageBox(msg, "RenameParameters")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))
