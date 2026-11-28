# Part 3: Underside (steps 13 to 17)

Steel plate pocket, AirPods cable bend pocket, cable drop holes, channels, back exit, feet.
Every sketch here goes on the **base bottom face**: the flat face inside the 3 mm chamfer.

Status: not yet run in Fusion. Send me any Check value that differs.

## Before you start: how to work upside down
1. Click **BOTTOM** on the ViewCube.
2. From below, left and right are swapped compared with the top view. Do not trust "left" by eye.
   Use the dimensions, then check from **TOP** with see-through on:
   right-click `Dock` in the browser > **Opacity Control** > 50%. Set it back to 100% when done.
3. Watch side = the post. AirPods side = the cradle. Back = where the stem leans.

## Centre-line helper (first thing in every sketch in this part)
1. **Line** from the origin toward the back, about 40 long. **Esc**.
2. Click it, press **X** (construction).
3. **Horizontal/Vertical** on it.
4. "On the centre line" below means: **Coincident** with this line.

---

## Step 13. Steel plate pocket

1. **Create Sketch** > click the base bottom face.
2. Add the centre-line helper.
3. **Center Rectangle** > click on the **front** side of the origin, on the centre line > drag about 71 x 35 > click > **Esc**.
4. **Coincident**: the rectangle's centre point, then the centre line.
5. **D**: an edge along X > `plate_l + 2 * clearance` (**71.00**).
6. **D**: an edge along Y > `plate_w + 2 * clearance` (**35.00**).
7. **D**: origin, then the centre point > along Y > `-plate_y` (**25.00**).
8. Check: black. The rectangle is on the front half (the post and cradle side).
9. **FINISH SKETCH**. Rename `Plate pocket`.
10. **E** > click inside the rectangle.
11. **Distance**: `plate_t + clearance` (**12.50**), going **up** into the base.
12. **Operation**: Cut. **OK**.

Check: **I** > pocket floor > the base top face: **9.500** (`plate_skin`).

---

## Step 14. AirPods cable bend pocket

The AirPods plug points up; its cable comes out of the bottom and turns sideways. This pocket gives
the cable room to bend (`bend_r` = 13.80).

1. **Create Sketch** > base bottom face.
2. **2-Point Rectangle** under the AirPods plug shaft (you can see the shaft as a small slot).
   Make it thin (about 6 wide in X) and about 17 long in Y, reaching from the front of the shaft
   toward the back.
3. **Esc**.
4. Draw a construction line down the middle of the rectangle (midpoint of the front edge to midpoint
   of the back edge) > select > **X**.
5. **D**: front edge (short) > `cable_w` (**5.60**).
6. **D**: origin to the construction line, along X > `pods_x` (55.00) on the AirPods side.
7. **D**: origin to the **front** edge, along Y > `-front_y + plug_hole_t / 2` (**18.40**) toward the front.
8. **D**: origin to the **back** edge, along Y > `-front_y - bend_r` (**1.20**) toward the front.
9. Check: black.
10. **FINISH SKETCH**. Rename `Bend pocket`.
11. **E** > the rectangle > **Distance** `relief_h` (**16.10**) up > **Cut** > **OK**.

Check: the pocket top is 16.10 above the table, where the plug body ends.

---

## Step 15. Cable drop holes

1. **Create Sketch** > base bottom face. Add the centre-line helper.
2. **Center Rectangle** behind the watch post area (watch side, a little toward the back). About 7 x 13. **Esc**.
3. **D**: X edge `plug_hole_t` (**6.80**), Y edge `plug_hole_w` (**12.65**).
4. **D**: origin to centre point along X: `pods_x` (55.00, watch side).
5. **D**: origin to centre point along Y: `w_hole_y` (**9.075**, toward the back).
6. **Center Rectangle** on the centre line, behind the stem area. About 7 x 13. **Esc**.
7. **Coincident**: its centre point with the centre line.
8. **D**: X edge `plug_hole_t`, Y edge `plug_hole_w`.
9. **D**: origin to centre point along Y: `s_hole_y` (**36.748**, toward the back).
10. Check: both black.
11. **FINISH SKETCH**. Rename `Drop holes`.
12. **E** > both rectangles (Shift-click) > **Extent Type** **All**, going up > **Cut** > **OK**.

Check (**TOP** view, house icon then **TOP**):
- One hole right behind the watch post, where the post groove ends.
- One hole just behind the stem's curved foot.
- A USB-C plug (12.35 x 6.5) fits through each.

---

## Step 16. Channels and back exit

### 16.1 The U channel (watch hole to AirPods)
1. **Create Sketch** > base bottom face. Add the centre-line helper.
2. **CREATE** > **Slot** > **Center to Center Slot**.
3. Slot A: click at the watch drop hole centre, then click toward the back (about 16 further back). Set width about 6. **Esc**.
4. **Center to Center Slot** again. Slot B: click exactly on Slot A's back centre point (it snaps), then click
   across to the AirPods side (about 110 across). Width about 6. **Esc**.
5. **Center to Center Slot** again. Slot C: click exactly on Slot B's end centre point, then click toward the
   front, to above the bend pocket. Width about 6. **Esc**.
6. **Horizontal/Vertical** on each slot's dashed centre line.
7. **D**:
   - Each slot's width (click one straight side, then the other straight side of the same slot):
     `cable_w` (**5.60**). Do this for A, B and C.
   - origin to Slot A's centre line, along X: `pods_x` (watch side).
   - origin to Slot C's centre line, along X: `pods_x` (AirPods side).
   - origin to Slot A's front centre point, along Y: `w_hole_y` (9.075, back).
   - origin to Slot B's centre line, along Y: `chan_y` (**25.00**, back).
   - origin to Slot C's front centre point, along Y: `-front_y` (**15.00**, front).

### 16.2 The back exit
1. **2-Point Rectangle** across the centre line, from Slot B back past the back edge of the base
   (about 16 wide, 30 long).
2. **Esc**.
3. **CONSTRAINTS** > **Symmetry**: click the left long edge, the right long edge, then the centre line.
4. **D**: the front (short) edge: `exit_w` (**15.80**).
5. **D**: origin to the front edge, along Y: `chan_y - cable_w / 2` (**22.20**).
6. **D**: a long edge: `30` (it sticks out past the back; the extra is in air).
7. Check: everything black.
8. **FINISH SKETCH**. Rename `Channels`.

### 16.3 Cut
1. **E** > Shift-click every region of the slots and the exit rectangle (the pieces inside the base).
2. **Distance**: `cable_w` (**5.60**) up.
3. **Operation**: Cut. **OK**.

Check:
- **BOTTOM**: a U channel from the watch hole, along the back, forward to the bend pocket.
  The exit slot runs from the U channel out of the back edge and over the MagSafe hole.
- **BACK**: one opening **15.80 x 5.60** at the bottom centre.
- Nothing cuts into the plate pocket.

---

## Step 17. Foot pockets

1. **Create Sketch** > base bottom face. Add the centre-line helper.
2. Also draw a construction line along X through the origin (**Line**, **X**, **Horizontal/Vertical**).
3. **Center Diameter Circle** near one corner of the base (about 80 out in X, 30 in Y), size about 10. **Esc**.
4. **D**: circle `foot_d` (**10.00**).
5. **D**: origin to circle centre along X: `foot_x` (**80.00**).
6. **D**: origin to circle centre along Y: `foot_y` (**30.00**).
7. **CREATE** > **Mirror** > **Objects**: the circle > **Mirror Line**: the centre line (Y) > **OK**.
8. **Mirror** > **Objects**: both circles > **Mirror Line**: the X construction line > **OK**. Four circles.
9. Check: all black.
10. **FINISH SKETCH**. Rename `Feet`.
11. **E** > Shift-click the 4 circles > **Distance** `foot_pocket` (**2.00**) up > **Cut** > **OK**.

Check: 4 pockets, none touching a channel. 3 mm feet in 2 mm pockets stand 1.00 proud.

Set `Dock` opacity back to 100% (right-click > **Opacity Control** > 100%).

**Ctrl+S**, `Part 3 done`. Next: `GUIDE-Part4.md`.
