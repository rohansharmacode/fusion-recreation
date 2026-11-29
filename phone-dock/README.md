# Floating-pad 3-in-1 dock (Fusion coursework)

iPhone 16 Pro on a floating MagSafe pad (portrait and landscape StandBy), Apple Watch on a chin-rest post,
AirPods Pro 2 (USB-C) in a raised cradle, steel weight plate in a pill-shaped base, one cable exit at the back.

| File | What it is |
|---|---|
| `PhoneStandParameters/` | Fusion script + manifest. Creates or updates the 100 user parameters. |
| `PARAMETERS.md` | Full parameter table: expression, value Fusion should show, unit, star, comment. |
| `booklet/dock-build-booklet.pdf` | Picture booklet: one page per step (grey = done, orange = new), actions, parameter names, sketch box. |
| `BUILD-METHOD.md` / `dock-build-method.pdf` | Master method: every step with drawing view, sketch plane, parameter names, expected values. The PDF holds the method, all guides and the parameter table. |
| `BUILD.md` | Start here: files to use, build order, parts to buy. |
| `GUIDE-Part0-files-and-basics.md` | Getting the script into Fusion (click by click) and Fusion basics. |
| `GUIDE-Part1.md` | Click-by-click Fusion steps 0 to 7 (parameters, base, post, cradle, stem, hub, pad, soft edges). |
| `GUIDE-Part2.md` | Steps 8 to 12: watch pocket, chin rest, cable paths. |
| `GUIDE-Part3.md` | Steps 13 to 17: underside (plate pocket, channels, exit, feet). |
| `GUIDE-Part4.md` | Steps 18 to 23: plate body, materials, renders, drawing, export. |
| `params_model.py` | Single source of truth for the parameters. |
| `build_script.py`, `build_table.py` | Regenerate the script and the table from the model. |
| `render/gen.py` | Generates the concept-render artboards from the model (orthographic views). |

Concept renders: Claude Design canvas "3-in-1 phone dock concept renders".

To change a value: edit `params_model.py`, then run `python3 build_script.py && python3 build_table.py`.

Not tested in Fusion yet. A mock run outside Fusion checked the script's add, update and delete logic only.
