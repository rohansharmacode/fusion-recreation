# 3-in-1 Dock: the build method (drawing + parameters + guide)

This is the master method. For every step it tells you:

- **Look at**: the drawing sheet and view that shows the shape (`dock-drawings.pdf`).
- **Sketch on**: the plane or face to start the sketch on.
- **Type these**: the parameter names to type in the dimension and feature boxes (never the bare number).
- **Expect**: the value Fusion should show after you type the name.
- **Clicks**: where the click-by-click instructions are.

## The method in one paragraph
Open the drawing on one screen and Fusion on the other. For each step, look at the drawing view to
see the shape and roughly where it goes. Start the sketch on the plane named in the table. Draw the
shape roughly. Constrain it. When you add each dimension, type the **parameter name** from the
"Type these" column, not the number on the drawing. Check that Fusion shows the "Expect" value.
Finish the sketch, make the feature (extrude, cut, fillet) with the parameter name in its box, do the
Check line, save. Next step.

## Why names, not numbers
The parameters already exist in your file (the script said `Added 100`). Typing `base_t` takes the
same time as typing `22`, but it links the model to the parameter. Change a value later and the model
follows. The marker sees parameters driving the model. The drawing rounds some values
(126.81 on the drawing is really 126.805), so typed numbers would also be slightly wrong.

## Setup (once)
| # | Do | Where |
|---|---|---|
| S1 | Script folder in Fusion's Scripts folder | Part 0, A1 to A3 |
| S2 | Preferences: Z up, mm | Part 1, 0.1 |
| S3 | New design, save as `3-in-1 Dock floating pad` | Part 1, 0.2 and 0.3 |
| S4 | Run PhoneStandParameters (arrow in Run column). Expect `Added 100` and `All derived values match` | Part 1, 0.4 (done) |
| S5 | Open `dock-drawings.pdf` and `PARAMETERS.md` next to Fusion | |

---

## Stage 1: Main body

| Step | Feature | Look at | Sketch on | Type these | Expect | Clicks |
|---|---|---|---|---|---|---|
| 1 | Pill outline (centre-to-centre slot, centred on origin) | Sheet 1, PLAN | XY plane | slot centre line `base_l - base_w`; end radius `base_r` | 120, R50 | Part 1, step 1 |
| 2a | Extrude base, New Body, name `Dock` | Sheet 1, FRONT | (sketch from step 1) | distance `base_t` | 22 | Part 1, 2.1 to 2.2 |
| 2b | Bottom chamfer | Sheet 1, note 4 | bottom edge loop | `base_chamfer` | 3 | Part 1, 2.3 |
| 3a | Watch post circle, extrude Join | Sheet 2, PLAN; Sheet 4, FRONT | base top face | Ø `post_d`; X `pods_x` (left); Y `-front_y` (front); extrude `post_h - base_t` | 35.5; 55; 15; 55.75 | Part 1, 3.1 to 3.3 |
| 3b | Post top round | Sheet 4, FRONT (R6) | top edge | `3 * fillet_r` | 6 | Part 1, 3.4 |
| 4a | Cradle block, extrude Join | Sheet 2, PLAN | base top face | `cradle_l` x `cradle_t`; centre `pods_x`, `-front_y`; extrude `pods_top_z - base_t` | 69.6 x 30.7; 55, 15; 23.1 | Part 1, 4.1 to 4.2 |
| 4b | Cradle corner rounds | Sheet 2, PLAN | 4 vertical edges | `2 * wall` | 8 | Part 1, 4.3 |
| 4c | AirPods well, cut | Sheet 2, PLAN and SECTION B-B | cradle top face | `well_l` x `well_t`; centre `pods_x`, `-front_y`; cut `-pods_well_d`; corners `2 * wall` | 61.6 x 22.7; -15; 8 | Part 1, 4.4 |
| 4d | Plug shaft, cut All down | Sheet 2, SECTION B-B | well floor | `plug_hole_w` x `plug_hole_t`; centre `pods_x`, `-front_y` | 12.65 x 6.8 | Part 1, 4.5 |
| 5a | Stem side profile (4 lines) | Sheet 3, SIDE PROFILE | YZ plane (+ Intersect the body) | angle `pad_tilt`; length `stem_len`; thickness `stem_t`; foot `stem_y` | 15°; 108.5; 12; 10 | Part 1, 5.1 to 5.3 |
| 5b | Extrude stem, Symmetric | Sheet 3, FRONT VIEW | (step 5a sketch) | whole length `stem_w_foot` | 32 | Part 1, 5.4 |
| 5c | Taper slivers, cut All | Sheet 3, FRONT VIEW | XZ plane | `stem_w / 2`, `stem_w_foot / 2`, `base_t`, `pad_z` | 11, 16, 22, 126.805 | Part 1, 5.5 to 5.6 |
| 6a | Hub circle + pad circle | Sheet 3, both views | stem front face | Ø `hub_d`, Ø `pad_d` (centre = midpoint of top edge) | 38.04, 63.4 | Part 1, 6.1 |
| 6b | Hub, extrude back Join | Sheet 3, SIDE PROFILE | (step 6a sketch) | `hub_t` | 12 | Part 1, 6.2 |
| 6c | Pad, extrude forward Join | Sheet 3, SIDE PROFILE | (step 6a sketch) | `pad_t` | 7.5 | Part 1, 6.3 |
| 6d | Puck pocket, cut | Sheet 3, SIDE PROFILE | pad front face | Ø `puck_pocket_d`; cut `-puck_t` | 55.7; -4.5 | Part 1, 6.4 |
| 7 | Soft edges (8 fillets in order) | Sheet 1, note 3 | edges listed | `stem_r`, `foot_blend_r`, `soft_r`, `fillet_r` | 4, 8, 3, 2 | Part 1, step 7 table |

Checkpoint after Stage 1: your model matches concept views 01 and 07 and Sheet 1. Save `Stage 1 done`.

---

## Stage 2: Watch pocket, chin rest, cable paths

| Step | Feature | Look at | Sketch on | Type these | Expect | Clicks |
|---|---|---|---|---|---|---|
| 8a | Offset plane `Watch face` | Sheet 4, SECTION C-C | from XZ plane | `watch_face_y` | -31.25 | Part 2, 8.1 |
| 8b | Watch pocket, Two Sides cut | Sheet 4, FRONT and C-C | `Watch face` | Ø `watch_pocket_d`; X `pods_x`; Z `watch_z`; back `watch_t`, front All | 27.8; 55; 60; 7 | Part 2, 8.2 to 8.3 |
| 9 | Chin rest, Two Sides Join, round | Sheet 4, FRONT and C-C | `Watch face` | `chin_w` x `chin_t`; top at `chin_z`; front `chin_d`, back `wall`; round `fillet_r` | 22 x 4; 40.5; 8, 4; 2 | Part 2, step 9 |
| 10a | Offset plane `Watch section` | Sheet 4, C-C | from YZ plane | `watch_x` | -55 | Part 2, 10.1 |
| 10b | Watch cable hole, Symmetric cut | Sheet 4, C-C | `Watch section` | height `plug_hole_t`; length `post_d + 2`; centre `w_hole_z`; width `plug_hole_w` | 6.8; 37.5; 49.5; 12.65 | Part 2, 10.2 |
| 10c | Post groove, Symmetric cut | Sheet 4, C-C | `Watch section` | depth `cable_g`; width `cable_g` | 5.1 | Part 2, 10.3 |
| 11a | MagSafe cable hole, Symmetric cut | Sheet 3, both views | YZ plane | `mag_hole_r - plug_hole_t / 2`, `mag_hole_r + plug_hole_t / 2`, `pad_skin + stem_t + 1`; width `plug_hole_w` | 21.05, 27.85, 16; 12.65 | Part 2, 11.1 |
| 11b | Stem groove, Symmetric cut | Sheet 3, SIDE PROFILE | YZ plane | depth `cable_g`; width `cable_g` | 5.1 | Part 2, 11.2 |
| 12 | Edge breaks on rims | | rims listed | `fillet_r / 4` | 0.5 | Part 2, step 12 |

Checkpoint: matches Sheet 3 and Sheet 4. Save `Stage 2 done`.

---

## Stage 3: Underside (all sketches on the base bottom face)

| Step | Feature | Look at | Type these | Expect | Clicks |
|---|---|---|---|---|---|
| 13 | Plate pocket, cut up | Sheet 2, UNDERSIDE and A-A | `plate_l + 2 * clearance` x `plate_w + 2 * clearance`; centre `-plate_y` (front); depth `plate_t + clearance` | 71 x 35; 25; 12.5 | Part 3, step 13 |
| 14 | AirPods bend pocket | Sheet 2, B-B | width `cable_w`; X `pods_x`; front edge `-front_y + plug_hole_t / 2`; back edge `-front_y - bend_r`; height `relief_h` | 5.6; 55; 18.4; 1.2; 16.1 | Part 3, step 14 |
| 15 | 2 drop holes, cut All | Sheet 2, PLAN and UNDERSIDE | `plug_hole_t` x `plug_hole_w`; watch hole `pods_x`, `w_hole_y`; MagSafe hole on centre line, `s_hole_y` | 6.8 x 12.65; 55, 9.075; 36.748 | Part 3, step 15 |
| 16 | U channel + back exit | Sheet 2, UNDERSIDE | slot width `cable_w`; `pods_x`, `w_hole_y`, `chan_y`, `-front_y`; exit `exit_w`, front edge `chan_y - cable_w / 2`; depth `cable_w` | 5.6; 55, 9.075, 25, 15; 15.8, 22.2; 5.6 | Part 3, step 16 |
| 17 | 4 foot pockets | Sheet 2, UNDERSIDE | Ø `foot_d`; `foot_x`, `foot_y`; depth `foot_pocket` | 10; 80, 30; 2 | Part 3, step 17 |

Checkpoint: matches Sheet 2. Save `Stage 3 done`.

---

## Stage 4: Finish and deliverables

| Step | Do | Type these | Expect | Clicks |
|---|---|---|---|---|
| 18 | Steel plate body (New Body) in the pocket | `plate_l` x `plate_w`, gaps `clearance`, thickness `plate_t` | 70 x 34, 0.5, 12 | Part 4, step 18 |
| 19 | Stand-in bodies for renders (phone, pucks, AirPods) | `phone_h`, `phone_w`, `phone_t`, `phone_corner_r`, `puck_d`, `puck_t`, `watch_d`, `watch_t`, `pods_w`, `pods_t`, `pods_h` | | Part 4, step 19 |
| 20 | Physical materials and appearances | | plate about 224 g | Part 4, step 20 |
| 21 | 4 renders (named views Hero, Front StandBy, Side, Rear structure) | | | Part 4, step 21 |
| 22 | Fusion drawing (use `dock-drawings.pdf` as the model answer) | | | Part 4, step 22 |
| 23 | Export `.f3d`, STL, PDF | | | Part 4, step 23 |

## Rules that apply to every step
1. Every sketch fully constrained (all black) before **FINISH SKETCH**.
2. Type the parameter name, never the number. If a step needs a value that is not in the table, stop and ask me.
3. After each feature, do the guide's **Check** line. If it differs, stop and send me the value.
4. Rename every sketch and body as the guide says. Save after every step.
5. No Configurations. Nothing inserted from other files.

## If something goes wrong
- **Dimension box turns red**: the name is misspelt. Compare with `PARAMETERS.md`.
- **Sketch stays blue**: a constraint is missing. Drag the blue part to see which way it moves, add the constraint that stops it.
- **Extrude goes the wrong way**: click the flip arrow, or put a minus in front of the name.
- **Fillet fails**: undo, do the edges one at a time, tell me which edge fails.
- **A Check value is off**: Ctrl+Z back to the last good step and send me a screenshot.
