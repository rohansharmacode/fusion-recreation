# How to build the 3-in-1 dock in Fusion (start here)

## Files you need
Only one thing goes into Fusion: the parameter script folder `PhoneStandParameters/`
(`PhoneStandParameters.py` + `PhoneStandParameters.manifest`). It creates all 100 user parameters
with comments and stars. It is a script you run, not geometry you insert, so it keeps to the
"never insert from other files" rule.

Do NOT insert phone, watch or AirPods models (GrabCAD, McMaster-Carr, etc.) and do NOT use
Configurations. Part 4 models simple stand-ins from the parameters.

Keep open on a second screen (do not insert into Fusion):
- `PARAMETERS.md`: every parameter and the value Fusion should show.
- The concept renders canvas, to compare shapes.

## Order
| Part | Steps | What you build | Guide |
|---|---|---|---|
| 0 | A, B | Download the script, put it in Fusion's Scripts folder, Fusion basics | `GUIDE-Part0-files-and-basics.md` |
| 1 | 0 to 7 | Preferences, run script, pill base, watch post, AirPods cradle, tapered stem, hub, pad, soft edges | `GUIDE-Part1.md` |
| 2 | 8 to 12 | Watch puck pocket, chin rest, cable holes and grooves in post and stem, edge breaks | `GUIDE-Part2.md` |
| 3 | 13 to 17 | Underside: steel plate pocket, AirPods bend pocket, drop holes, channels, back exit, feet | `GUIDE-Part3.md` |
| 4 | 18 to 23 | Plate body, reference bodies, materials, renders, drawing, exports | `GUIDE-Part4.md` |

Save after every step with a short comment. Each step ends with a **Check** line: if your value
differs, stop and send me the number.

## Real parts to buy (not modelled in detail)
- Apple MagSafe charger (55.4 x 4.5), Apple Watch magnetic charger (27.5 x 7), USB-C cable for the AirPods.
- Steel flat bar cut to 70 x 34 x 12 mm (about 224 g), glued into the pocket.
- 4 rubber feet, 10 mm diameter, 3 mm thick.
