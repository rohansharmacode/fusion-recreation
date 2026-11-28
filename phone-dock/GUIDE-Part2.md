# Floating-pad 3-in-1 dock: Fusion guide, Part 2 (steps 8 to 12)

Part 2 adds the watch puck pocket, chin rest and the cable paths down the post and stem.
Do Part 1 first. Same conventions: X right, Y back (+Y), Z up. Every sketch fully constrained.

Cable rule used everywhere: wherever a cable has to pass *through* the part, the hole is
plug-sized (`plug_hole_w` x `plug_hole_t` = 12.65 x 6.80), so the USB-C end fits through it.
Where a cable only runs *along* a surface, it lies in an open groove (`cable_g` = 5.10 wide)
that you press it into. You never have to thread a charger puck through anything.

Status: not yet run in Fusion. Tell me any Check value that differs.

---

## Step 8. Watch puck pocket

### 8a. Plane at the puck face
1. **SOLID** > **CONSTRUCT** > **Offset Plane**. Click the **XZ** plane (the front plane).
2. **Distance**: `watch_face_y`. Expected **-31.25**. **OK**.
3. Look from **RIGHT**: the plane must be in front of the post (on the left of the screen),
   1.5 mm behind the post's front-most line. If it is behind the post instead, edit the plane
   (double-click it in the timeline) and type `-watch_face_y`.
4. Rename the plane `Watch face`.

### 8b. Pocket
1. **Create Sketch** > click the `Watch face` plane.
2. **Center Diameter Circle**: centre rough point (-55, 60), any size.
3. Dimensions (D):
   - Diameter: `watch_pocket_d`. Expected **27.80**.
   - Origin to centre, horizontal: `pods_x` (55.00, centre is left of the origin).
   - Origin to centre, vertical: `watch_z` (60.00).
4. **FINISH SKETCH**. Rename `Watch pocket`.
5. **Extrude**: profile = the circle. **Direction**: Two Sides.
   - Side 1: **Distance** `watch_t` toward the **back** (into the post). Expected **7.00**.
   - Side 2: **Extent** All toward the **front** (clears the curved front of the post).
   - **Operation**: Cut. **OK**.

Check: from **FRONT**, a 27.80 round pocket on the post, centre 60.00 above the table.
Measure pocket floor to the `Watch face` plane: **7.00**. Pocket floor is at Y = -24.25.

---

## Step 9. Chin rest

1. **Create Sketch** > click the `Watch face` plane again.
2. **Center Rectangle**: centre rough point (-55, 38).
3. Dimensions:
   - Width (X): `chin_w`. Expected **22.00**.
   - Height (Z): `chin_t`. Expected **4.00**.
   - Origin to centre, horizontal: `pods_x` (55.00).
   - Origin to **top edge**, vertical: `chin_z`. Expected **40.50**.
     (Add a **Horizontal/Vertical** constraint to the top edge first if needed.)
4. **FINISH SKETCH**. Rename `Chin rest`.
5. **Extrude**: profile = the rectangle. **Direction**: Two Sides.
   - Side 1: `chin_d` toward the **front**. Expected **8.00**.
   - Side 2: `wall` toward the **back** (into the post). Expected **4.00**.
   - **Operation**: Join. **OK**.
6. **Fillet**: the 2 front top edges and 2 front vertical edges of the chin rest, `fillet_r` (2.00).

Check: chin top is **40.50** above the table, 19.50 below the pocket centre
(half of `watch_case_w` = 39 / 2). A watch on its side sits on it with its back on the puck.

---

## Step 10. Watch cable path (pocket to base)

All three cuts in this step are sketched on one plane through the post centre.

### 10a. Plane through the post centre
1. **CONSTRUCT** > **Offset Plane**: click the **YZ** plane. **Distance**: `watch_x` (**-55.00**).
2. Look from **FRONT**: the plane must pass through the middle of the post. If it is on the
   right side, edit it and type `pods_x` instead.
3. Rename `Watch section`.

### 10b. Hole from the pocket to the back of the post
1. **Create Sketch** on `Watch section`. Look from **RIGHT** (front of dock on the left).
2. **Project / Include** > **Intersect**: click the `Dock` body. You get the section outline. Close.
3. **Two-Point Rectangle**: from the pocket floor line to a little past the post back.
4. Constraints and dimensions:
   - Front edge **Coincident** with the pocket floor line.
   - Height: `plug_hole_t` (**6.80**).
   - Origin to rectangle **centre line**, vertical: `w_hole_z` (**49.50**).
     Easiest: draw a horizontal construction line through the middle (Midpoint of both short edges)
     and dimension that to the origin.
   - Length: `post_d + 2` (**37.50**) so it runs out of the post back.
5. **FINISH SKETCH**. Rename `Watch hole`.
6. **Extrude**: **Symmetric**, **Whole Length** `plug_hole_w` (**12.65**). **Cut**. **OK**.

Check: from **BACK**, a 12.65 x 6.80 hole comes out of the post back, its bottom edge level
with the pocket's bottom rim (46.10 above the table).

### 10c. Open groove down the post back
1. **Create Sketch** on `Watch section`. **Intersect** the `Dock` body again.
2. **Two-Point Rectangle** on the post back, from the hole down to the base top.
3. Dimensions:
   - Width (Y): `cable_g` (**5.10**), with the back edge **Coincident** to the post back line
     extended (draw the rectangle 1 mm past the back and dimension the overlap `1`, or make the
     back edge collinear and add the width inward).
   - Bottom edge **Coincident** with the base top line (Z 22.00).
   - Top edge **Coincident** with the top edge of the hole from 10b.
4. **FINISH SKETCH**. Rename `Watch groove`.
5. **Extrude**: **Symmetric**, **Whole Length** `cable_g` (**5.10**). **Cut**. **OK**.

Check: from **BACK**, a 5.10 wide slot runs from the hole straight down to the base.
The cable presses in from behind. The hole in the base below comes in Part 3.

---

## Step 11. MagSafe cable path (pad to base)

### 11a. Hole from the pocket bottom through pad and stem
1. **Create Sketch** on the **YZ** plane. Look from **RIGHT**.
2. **Intersect** the `Dock` body.
3. Find the puck pocket in the section: a short line (the pocket floor), 55.70 long, leaning 15 deg.
   Draw a point on its **Midpoint** (this is the pad centre in section).
4. **Line**: draw 4 lines as a rectangle that starts on the pocket floor and goes back through
   the pad skin and the stem, near the **lower** end of the pocket floor:
   - Two long lines **Perpendicular** to the pocket floor line.
   - Front short line **Collinear** with the pocket floor line.
5. Dimensions:
   - Midpoint point to the upper long line: `mag_hole_r - plug_hole_t / 2` (**21.05**).
   - Midpoint point to the lower long line: `mag_hole_r + plug_hole_t / 2` (**27.85**, the pocket rim).
   - Length of a long line: `pad_skin + stem_t + 1` (**16.00**).
6. **FINISH SKETCH**. Rename `MagSafe hole`.
7. **Extrude**: **Symmetric**, **Whole Length** `plug_hole_w` (**12.65**). **Cut**. **OK**.

Check: from **FRONT**, a 12.65 x 6.80 slot sits at the bottom of the puck pocket, touching its rim.
From **BACK**, it comes out of the stem back, below the hub.

### 11b. Open groove down the stem back
1. **Create Sketch** on the **YZ** plane. **Intersect** the `Dock` body.
2. **Line**: a 4-sided strip on the stem back:
   - Back long line **Collinear** with the stem back line of the section.
   - Front long line **Parallel**, distance `cable_g` (**5.10**) inside the stem.
   - Bottom short line **Coincident** with the base top line (horizontal).
   - Top short line **Coincident** with the upper wall of the hole from 11a.
3. **FINISH SKETCH**. Rename `Stem groove`.
4. **Extrude**: **Symmetric**, **Whole Length** `cable_g` (**5.10**). **Cut**. **OK**.

Check: from **BACK**, a 5.10 slot runs from the MagSafe hole down the stem to the base.
The stem keeps 6.90 of material in front of the groove (`stem_t - cable_g`).

---

## Step 12. Small edge breaks

**Fillet**, one feature, **Radius** `fillet_r / 4` (**0.50**), on:
- the front rim of the puck pocket (pad) and the watch pocket rim,
- the top rim of the AirPods well,
- the outer edges of the two grooves and the two holes where they leave the part.

If one edge fails, remove it from the selection and carry on; tell me which.

Check: no sharp edge a hand or cable can catch on. **File** > **Save** (comment: `Part 2 done`).
