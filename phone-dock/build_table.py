"""Writes PARAMETERS.md from params_model.PARAMS."""
from params_model import PARAMS, evaluate
V = evaluate()
OLD = {"view_angle": "pad_tilt (lean from vertical, not view angle)", "lip_h": "none (no ledge: MagSafe holds the phone)",
       "ledge_z": "pad_z", "rest_margin": "none", "bay_w": "cradle_l", "slot_w": "none (no phone slot)", "case_t": "none",
       "chan_y": "none (underside wiring simplified)", "w_hole_y": "none (watch cable runs off the back)",
       "s_hole_y": "none (MagSafe cable runs off the back)", "exit_w": "AirPods channel only (cable_w)", "exit_h": "none",
       "plate_l": "none (no steel plate)", "plate_w": "none (no steel plate)", "plate_t": "none (no steel plate)",
       "plate_y": "none (no steel plate)", "plate_top": "none (no steel plate)", "bend_h": "none (blind plug socket, no bend pocket)",
       "chan_w": "none (no underside channel)"}
def is_num(e):
    try: float(e); return True
    except ValueError: return False
lines = ["# Floating-pad dock: user parameters", "",
         f"{len(PARAMS)} parameters, {sum(1 for p in PARAMS if p[3])} starred. Generated from `params_model.py` (run `python3 build_table.py`).",
         "Driving = typed number. Derived = expression; the Value column is what Fusion should show.", "",
         "| # | Name | Expression | Value | Unit | Star | Comment |", "|---|---|---|---|---|---|---|"]
for i, (n, e, u, s, c) in enumerate(PARAMS, 1):
    val = e if is_num(e) else f"{V[n]:.3f}".rstrip("0").rstrip(".")
    lines.append(f"| {i} | `{n}` | `{e}` | {val} | {u} | {'yes' if s else ''} | {c} |")
lines += ["", "## Removed parameters", "", "| Old | Replaced by |", "|---|---|"]
lines += [f"| `{k}` | {v} |" for k, v in OLD.items()]
lines += ["", "## Checks", "", "These four must stay above 0. The script warns if one is not.", ""]
for n in ("cam_gap", "port_gap", "land_gap", "pods_gap"):
    lines.append(f"- `{n}` = {V[n]:.3f} mm")
open("PARAMETERS.md", "w").write("\n".join(lines) + "\n")
print("ok")
