"""Writes PhoneStandParameters/PhoneStandParameters.py from params_model.PARAMS."""
import os, pprint
from params_model import PARAMS, evaluate

V = evaluate()
OLD = ["view_angle", "lip_h", "ledge_z", "rest_margin", "bay_w", "slot_w", "case_t",
       "chan_y", "w_hole_y", "s_hole_y", "exit_w", "exit_h",
       "plate_l", "plate_w", "plate_t", "plate_y", "plate_top", "bend_h", "chan_w",
       "plate_skin", "relief_h", "cable_w"]

TEMPLATE = '''"""PhoneStandParameters: creates or updates the user parameters for the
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
PARAMS = __PARAMS__

# Parameters this design no longer uses (wedge design; simplified underside wiring)
OLD = __OLD__

# Values this script expects Fusion to compute (mm or deg)
EXPECTED = __EXPECTED__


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
            msg += "\\nRemoved old: " + ", ".join(removed)
        if kept:
            msg += "\\nOld still used by features (delete by hand later): " + ", ".join(kept)
        msg += "\\n\\n" + ("All derived values match." if not bad else "MISMATCH:\\n" + "\\n".join(bad))
        if checks:
            msg += "\\n\\nCHECK FAILED (must be > 0): " + ", ".join(checks)
        ui.messageBox(msg, "PhoneStandParameters")
    except Exception:
        if ui:
            ui.messageBox("Failed:\\n{}".format(traceback.format_exc()))
'''

out = TEMPLATE.replace("__PARAMS__", pprint.pformat(PARAMS, width=120)) \
              .replace("__OLD__", repr(OLD)) \
              .replace("__EXPECTED__", pprint.pformat({k: round(v, 6) for k, v in V.items()}, width=100))
os.makedirs("PhoneStandParameters", exist_ok=True)
with open("PhoneStandParameters/PhoneStandParameters.py", "w") as f:
    f.write(out)
with open("PhoneStandParameters/PhoneStandParameters.manifest", "w") as f:
    f.write('''{
  "autodeskProduct": "Fusion",
  "type": "script",
  "author": "",
  "description": {
    "": "Creates the user parameters for the floating-pad 3-in-1 dock"
  },
  "supportedOS": "windows|mac",
  "editEnabled": true
}
''')
print("wrote", len(PARAMS), "params")
