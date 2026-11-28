# Floating-pad 3-in-1 dock: Fusion guide, Part 3 (steps 13 to 17)

Part 3 is the underside: steel plate pocket, AirPods cable bend pocket, cable drop holes,
channels, back exit and feet. All sketches go on the base **bottom face** (the flat face inside
the chamfer).

Viewing tip: from **BOTTOM** on the ViewCube, left and right can look swapped. Trust the
dimensions, and after each cut look from **TOP** to see that it landed on the right side
(watch side = left, AirPods side = right, back = away from you).

Centre-line helper (use it in every sketch here): draw a **construction** line from the origin
along the Y direction and give it a **Horizontal/Vertical** constraint. "On the centre line"
below means **Coincident** with it.

Status: not yet run in Fusion.

---

## Step 13. Steel plate pocket

1. **Create Sketch** > click the base bottom face. Add the centre-line helper.
2. **Center Rectangle**, centre on the centre line, toward the **front**.
3. Dimensions:
   - X length: `plate_l + 2 * clearance` (**71.00**).
   - Y length: `plate_w + 2 * clearance` (**35.00**).
   - Origin to centre (along Y): `-plate_y` (**25.00**, toward the front).
4. **FINISH SKETCH**. Rename `Plate pocket`.
5. **Extrude**: **Distance** `plate_t + clearance` (**12.50**) up into the base. **Cut**. **OK**.

Check: measure pocket floor to the base top face: **9.50** (`plate_skin`). From **TOP** with the
body see-through (right-click `Dock` > **Opacity Control** 50%), the pocket is between the post and
the cradle, in the front half.

---

## Step 14. AirPods cable bend pocket

The AirPods plug points up. Its cable leaves the plug bottom and must turn sideways. This pocket
gives it room for `bend_r` (13.80).

1. **Create Sketch** > base bottom face.
2. **Two-Point Rectangle** under the AirPods plug shaft (right side, front).
3. Dimensions:
   - X width: `cable_w` (**5.60**), centred on the shaft: dimension origin to the rectangle's
     vertical centre line = `pods_x` (55.00).
   - Front edge to origin (along Y): `-front_y + plug_hole_t / 2` (**18.40**, toward the front).
   - Back edge to origin (along Y): `-front_y - bend_r` (**1.20**, toward the front).
4. **FINISH SKETCH**. Rename `Bend pocket`.
5. **Extrude**: **Distance** `relief_h` (**16.10**) up. **Cut**. **OK**.

Check: the pocket top meets the bottom of the plug shaft area 16.10 above the table, which is
exactly where the plug overmould ends (`pods_floor_z - (plug_l - plug_tip)`).

---

## Step 15. Cable drop holes (watch and MagSafe)

1. **Create Sketch** > base bottom face. Add the centre-line helper.
2. Two **Center Rectangles**, each 6.80 wide in X and 12.65 long in Y:
   - Watch hole: centre at X = `pods_x` on the **left** (watch side), Y = `w_hole_y` toward the back.
   - MagSafe hole: centre on the centre line, Y = `s_hole_y` toward the back.
3. Dimensions for each: X `plug_hole_t` (**6.80**), Y `plug_hole_w` (**12.65**); centres
   `pods_x` (55.00) / `w_hole_y` (**9.075**) and centre line / `s_hole_y` (**36.748**).
4. **FINISH SKETCH**. Rename `Drop holes`.
5. **Extrude**: both rectangles, **Extent** All, up. **Cut**. **OK**.

Check from **TOP**: one hole sits right behind the watch post, meeting the bottom of the post
groove from step 10c. The other sits just behind the stem blend. Each is big enough to push a
USB-C plug through from the top.

---

## Step 16. Channels and back exit

1. **Create Sketch** > base bottom face. Add the centre-line helper.
2. **CREATE** > **Slot** > **Center to Center Slot**, width `cable_w` (**5.60**) for all three:
   - A: from (watch X, `w_hole_y`) to (watch X, `chan_y`).
   - B: from the end of A across to (AirPods X, `chan_y`). Snap its first centre onto A's end.
   - C: from the end of B forward to (AirPods X, `front_y`). Snap onto B's end.
3. Dimensions: A's line to origin, X: `pods_x`; C's line to origin, X: `pods_x`;
   B's line to origin, Y: `chan_y` (**25.00**); A's start, Y: `w_hole_y` (**9.075**);
   C's end, Y: `-front_y` (**15.00**, front). Slot width `cable_w` on one slot; add **Equal**
   to the other two.
4. Exit: **Two-Point Rectangle** across the centre line, from the B channel back past the back edge:
   - Width: `exit_w` (**15.80**), **Symmetric** about the centre line
     (**Symmetry** constraint: the two long edges and the centre line).
   - Front edge to origin, Y: `chan_y - cable_w / 2` (**22.20**).
   - Length: `30` (it must cross the back edge; the extra is in air).
5. **FINISH SKETCH**. Rename `Channels`.
6. **Extrude**: all channel and exit regions (Shift-click), **Distance** `cable_w` (**5.60**) up. **Cut**.

Check from **BOTTOM**: a U-shaped channel joins the watch hole, runs along the back, and comes
forward to the AirPods bend pocket. The exit slot runs from that channel out of the back edge and
covers the MagSafe drop hole. From **BACK**: one slot **15.80 x 5.60** at the bottom centre.
Nothing cuts into the plate pocket.

---

## Step 17. Foot pockets

1. **Create Sketch** > base bottom face. Add the centre-line helper and a construction line
   along X through the origin.
2. **Center Diameter Circle** at the back-right area. Diameter `foot_d` (**10.00**).
   Centre: X `foot_x` (**80.00**), Y `foot_y` (**30.00**) from the origin.
3. **Mirror** the circle about the centre line, then mirror both about the X construction line.
   Four circles.
4. **FINISH SKETCH**. Rename `Feet`.
5. **Extrude**: 4 circles, **Distance** `foot_pocket` (**2.00**) up. **Cut**.

Check: 4 pockets, none touching a channel (nearest channel ends at X 57.8; feet start at X 75).
3 mm rubber feet in 2 mm pockets stand 1.00 proud (`foot_gap`).

**File** > **Save** (comment: `Part 3 done`).
