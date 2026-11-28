# Part 2: Watch pocket, chin rest, cable paths (steps 8 to 12)

Do Part 1 first. Each numbered line is one action. Basics (B1 to B12) are in Part 0.

Cable rule: where a cable goes **through** the part, the hole is plug-sized (12.65 x 6.80) so the
USB-C end fits. Where a cable runs **along** a surface, it presses into an open groove (5.10 wide).
You never thread a charger puck through anything.

Status: not yet run in Fusion. Send me any Check value that differs.

---

## Step 8. Watch puck pocket

### 8.1 Make a plane at the puck face
1. **SOLID** > **CONSTRUCT** > **Offset Plane**.
2. Click the **XZ** plane (in the browser: **Origin** > **XZ**, or the vertical orange plane facing the front).
3. In the **Distance** box type `watch_face_y`, press **Tab**. Expected **-31.25**.
4. Look at the preview: the new plane must be **in front of** the post (toward the watch side).
5. If the preview is behind the post, change the box to `-watch_face_y`.
6. Click **OK**.
7. Browser > **Construction** > rename `Plane1` to `Watch face`.
8. Check: click **RIGHT** on the ViewCube. The plane edge shows as a line just inside the front
   of the post (1.5 behind its front-most point).

### 8.2 Pocket sketch
1. **Create Sketch** > click the `Watch face` plane (click its edge in the view, or the name in the browser).
2. **Center Diameter Circle** > click at rough point (-55, 60) (over the post, high up) > drag about 28 > click > **Esc**.
3. **D** > the circle > `watch_pocket_d` > Enter. Expected **27.80**.
4. **D** > origin, then circle centre > move up > place > `pods_x` > Enter. Expected 55.00 (centre is left).
5. **D** > origin, then circle centre > move sideways > place > `watch_z` > Enter. Expected **60.00**.
6. **Esc**. Check: circle black.
7. **FINISH SKETCH**. Rename `Watch pocket`.

### 8.3 Cut the pocket
1. **E** > click inside the circle.
2. **Direction**: **Two Sides**.
3. **Side 1**: **Extent Type** Distance, **Distance** `watch_t`, pointing **back** into the post. Expected 7.00.
4. **Side 2**: **Extent Type** **All**, pointing **forward**.
5. **Operation**: Cut. **OK**.

Check:
- **FRONT** view: a round pocket on the post.
- **I** > the pocket floor > the `Watch face` plane: **7.000**.

---

## Step 9. Chin rest

### 9.1 Sketch
1. **Create Sketch** > the `Watch face` plane again.
2. **Center Rectangle** > click at rough point (-55, 38) (just under the pocket) > drag about 22 x 4 > click > **Esc**.
3. **D**: top edge `chin_w` (**22.00**); side edge `chin_t` (**4.00**).
4. **D**: origin, then the rectangle centre point, horizontal: `pods_x` (55.00).
5. **D**: origin, then the **top edge**, vertical: `chin_z` (**40.50**).
6. If an edge is still blue: **Horizontal/Vertical** on the top edge.
7. **FINISH SKETCH**. Rename `Chin rest`.

### 9.2 Extrude
1. **E** > click inside the small rectangle.
2. **Direction**: **Two Sides**.
3. **Side 1**: Distance `chin_d`, pointing **forward**. Expected 8.00.
4. **Side 2**: Distance `wall`, pointing **back** into the post. Expected 4.00.
5. **Operation**: Join. **OK**.

### 9.3 Round it
1. **F** > click the 2 front vertical edges and the front top edge of the chin rest.
2. **Radius**: `fillet_r` (2.00). **OK**.

Check: **I** > chin top face > **Origin** > **XY**: **40.500**.
That is 19.50 below the pocket centre, half the watch case width (39 / 2).

---

## Step 10. Watch cable path

### 10.1 Plane through the post centre
1. **CONSTRUCT** > **Offset Plane** > click the **YZ** plane.
2. **Distance**: `watch_x`. Expected **-55.00**.
3. Check the preview cuts through the **middle of the post** (left side). If it is on the right side,
   type `pods_x` instead.
4. **OK**. Rename the plane `Watch section`.

### 10.2 Hole from the pocket to the back of the post
1. **Create Sketch** > click `Watch section`.
2. Click **RIGHT** on the ViewCube (front on the left).
3. **CREATE** > **Project / Include** > **Intersect** > click the `Dock` body > **OK**.
   The purple outline shows the post with the pocket cut into its front.
4. **CREATE** > **Rectangle** > **2-Point Rectangle**.
5. Click a first corner on the pocket floor line (the vertical purple line at the back of the
   pocket), a little above the pocket's bottom corner.
6. Click the second corner to the right of the post back, so the rectangle runs right through the post.
7. **Esc**.
8. **Coincident**: the rectangle's left edge, then the pocket floor line (they become one line).
9. **D**: a vertical (short) edge > `plug_hole_t` (**6.80**).
10. **D**: a horizontal (long) edge > `post_d + 2` (**37.50**).
11. Draw a construction line across the middle: **Line** from the midpoint of the left edge to the
    midpoint of the right edge (watch for the midpoint triangle snap) > **Esc** > select it > **X**.
12. **D**: origin, then the construction line > vertical > `w_hole_z` (**49.50**).
13. Check: black. The rectangle's bottom edge is level with the bottom of the pocket (46.10).
14. **FINISH SKETCH**. Rename `Watch hole`.
15. **E** > click inside the rectangle (the parts inside the post).
16. **Direction**: Symmetric. **Measurement**: Whole Length. **Distance**: `plug_hole_w` (**12.65**).
17. **Operation**: Cut. **OK**.

Check: **BACK** view: a 12.65 x 6.80 hole comes out of the back of the post.

### 10.3 Open groove down the post back
1. **Create Sketch** > `Watch section`. **RIGHT** view.
2. **Intersect** the `Dock` body again (**Project / Include** > **Intersect** > `Dock` > **OK**).
3. **2-Point Rectangle**: first corner just right of the post back line, at the bottom of the hole;
   second corner inside the post, down at the base top line.
4. **Esc**.
5. **Coincident**: the bottom edge with the purple base top line.
6. **Coincident**: the top edge with the top of the hole from 10.2 (the purple line of the hole's top wall).
7. **D**: the left (inner) edge to the purple post back line: `cable_g` (**5.10**) inside the post.
8. **D**: the rectangle's width (horizontal edge): `cable_g + 1` (6.10), so it overhangs the post back by 1.
9. Check: black.
10. **FINISH SKETCH**. Rename `Watch groove`.
11. **E** > the rectangle region(s) > **Symmetric**, **Whole Length**, `cable_g` (**5.10**) > **Cut** > **OK**.

Check: **BACK** view: a 5.10 wide slot runs from the hole straight down to the base.

---

## Step 11. MagSafe cable path

### 11.1 Hole at the bottom of the puck pocket
1. **Create Sketch** > click the **YZ** plane (Origin > YZ). **RIGHT** view.
2. **Intersect** the `Dock` body (outline of stem, hub, pad and pocket).
3. Zoom to the pad. Find the pocket floor: a straight purple line 55.70 long, leaning 15 degrees.
4. **CREATE** > **Point** > click the **midpoint** of the pocket floor line (triangle snap). This is the pad centre.
5. **Line** tool, draw 4 lines as a rectangle near the **lower end** of the pocket floor line:
   1. Start ON the pocket floor line, about 21 below the centre point.
   2. Go back (right, into the pad and stem) about 16.
   3. Go down (along the pad) about 7.
   4. Go forward to the pocket floor line again.
   5. Close along the pocket floor line. **Esc**.
6. **Collinear**: the front short line and the pocket floor line.
7. **Perpendicular**: one long line and the pocket floor line. **Parallel**: the two long lines.
8. **D**: centre point to the upper long line: `mag_hole_r - plug_hole_t / 2` (**21.05**).
9. **D**: centre point to the lower long line: `mag_hole_r + plug_hole_t / 2` (**27.85**, the pocket rim).
10. **D**: one long line's length: `pad_skin + stem_t + 1` (**16.00**).
11. Check: black.
12. **FINISH SKETCH**. Rename `MagSafe hole`.
13. **E** > the rectangle region(s) > **Symmetric**, **Whole Length**, `plug_hole_w` (**12.65**) > **Cut** > **OK**.

Check: **FRONT**: a 12.65 x 6.80 slot at the bottom of the puck pocket, touching its rim.
**BACK**: it comes out of the stem back, below the hub.

### 11.2 Open groove down the stem back
1. **Create Sketch** > **YZ** plane. **RIGHT** view.
2. **Intersect** the `Dock` body.
3. **Line**: draw a thin 4-sided strip on the back of the stem, from just below the hole down to the base:
   1. Start on the stem back line, at the hole.
   2. Go down along the stem back to the base top.
   3. Go a little forward (into the stem) along the base top.
   4. Go back up, parallel, to the hole.
   5. Close. **Esc**.
4. **Collinear**: the back long line with the purple stem back line.
5. **Parallel**: the two long lines.
6. **Coincident**: the bottom short line's ends with the purple base top line.
7. **Coincident**: the top short line with the upper wall of the hole from 11.1.
8. **D**: distance between the two long lines: `cable_g` (**5.10**).
9. Check: black.
10. **FINISH SKETCH**. Rename `Stem groove`.
11. **E** > the strip > **Symmetric**, **Whole Length**, `cable_g` (**5.10**) > **Cut** > **OK**.

Check: **BACK**: a 5.10 slot from the MagSafe hole down the stem to the base.

---

## Step 12. Small edge breaks

1. Press **F**.
2. Click these edges (Ctrl-click to add; orbit as needed):
   - the front rim of the MagSafe pocket,
   - the front rim of the watch pocket,
   - the top rim of the AirPods well,
   - the outer edges of the watch groove and stem groove,
   - the edges where the two holes come out of the post back and stem back.
3. **Radius**: `fillet_r / 4` (0.50).
4. **OK**.
5. If Fusion shows an error, Ctrl-click to remove the last edge you added and try again. Tell me which edge failed.

**Ctrl+S**, `Part 2 done`. Next: `GUIDE-Part3.md`.
