# Floating-pad 3-in-1 dock: Fusion guide, Part 1 (steps 0 to 6)

Part 1 builds the main body: parameters, pill base, watch post, AirPods cradle, stem and MagSafe pad.
Part 2 (watch pocket, chin rest, cable grooves, fillets), Part 3 (underside: plate pocket, channels,
exit, feet) and Part 4 (appearances, renders, drawing, export) come later.

Coordinates in this guide: X = left to right, Y = front to back (back is +Y), Z = up.
"Rough point" means click near that spot; the dimensions fix it exactly.
Every sketch must end fully constrained: all lines black, and the Sketch Palette shows no blue.

Status: written from the parameter model. Not yet run in Fusion. If a value in a Check line differs,
stop and tell me the value you see.

---

## Step 0. Set up the file and load the parameters

### 0a. Preferences (do this before you make the new design)
1. Click your initials (top right) > **Preferences**.
2. **General** > **Design**: set **Default modeling orientation** to **Z up**.
3. **Default Units** > **Design**: set **Default units for new design** to **Millimeter**.
4. Click **OK**.

### 0b. New design
1. **File** > **New Design**.
2. Check the browser (left): the top item has a timeline at the bottom of the screen.
   If no timeline: right-click the top browser item > **Capture Design History**.
3. **File** > **Save**, name: `3-in-1 Dock floating pad`. Save it in your coursework project.
   Do not reuse the wedge file: the old features use parameters this design deletes.

### 0c. Put the new script in place
The script folder holds two files: `PhoneStandParameters.py` and `PhoneStandParameters.manifest`
(in this repo under `phone-dock/PhoneStandParameters/`).

- If the old script is already in your Fusion Scripts folder, replace both files with the new ones:
  - Windows: `%APPDATA%\Autodesk\Autodesk Fusion 360\API\Scripts\PhoneStandParameters\`
  - Mac: `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts/PhoneStandParameters/`
- If it is not there: **UTILITIES** tab > **ADD-INS** > **Scripts and Add-Ins** (Shift+S) >
  click **+** next to the search box > **Script or add-in from device** > select the
  `PhoneStandParameters` folder.

### 0d. Run it
1. **UTILITIES** > **ADD-INS** > **Scripts and Add-Ins** (Shift+S).
2. Select **PhoneStandParameters** > **Run**.

Check: a message box says
`Added 87, updated 0 (total 87 parameters).` and `All derived values match.`
No "CHECK FAILED" line.

3. **SOLID** > **MODIFY** > **Change Parameters**. Expand **User Parameters**.

Check: 87 rows, 22 starred (the star column on the left). Spot values:
`pad_z` = 126.805 mm, `pad_y` = 38.082 mm, `stem_len` = 108.502 mm, `post_h` = 77.75 mm,
`pods_top_z` = 45.10 mm, `cam_gap` = 1.505 mm.

4. Click **OK**. **File** > **Save** (comment: `Step 0 parameters`).

---

## Step 1. Base sketch (pill outline)

1. **SOLID** > **CREATE** > **Create Sketch**. Click the **XY** plane (the flat ground plane).
2. **CREATE** > **Slot** > **Center to Center Slot**.
   - Click 1st centre: rough point (-60, 0).
   - Click 2nd centre: rough point (60, 0), keep it level.
   - Move out and click to set the width: about 100 wide.
   - If Fusion shows value boxes while you draw, press Esc on them; you add dimensions next.
3. Constraints (**SKETCH** > **CONSTRAINTS**):
   - **Horizontal/Vertical**: click the dashed centre line of the slot. It becomes horizontal.
   - **Midpoint**: click the dashed centre line, then the origin point. The slot centres on the origin.
4. Dimensions (**CREATE** > **Sketch Dimension**, or press D):
   - Click the dashed centre line, place the dimension above. Type `base_l - base_w`. Enter.
     Expected: **120.00**.
   - Click one end arc, place it outside. Fusion offers a radius or diameter; make it a radius and
     type `base_r`. Enter. Expected: **R50.00**.

Check: all slot lines are black. Sketch Palette shows the sketch is fully constrained
(the browser sketch icon has no red or the profile is shaded with no blue lines).
Total length end to end is 220 (120 + 2 x 50).

5. **FINISH SKETCH**. In the browser, rename the sketch `Base outline` (double-click its name).

---

## Step 2. Base body and bottom shadow line

1. **SOLID** > **CREATE** > **Extrude**.
   - Profile: click inside the pill.
   - **Direction**: One Side. **Extent**: Distance. **Distance**: `base_t`.
   - **Operation**: New Body.
   - Click **OK**.
2. In the browser, open **Bodies**, rename the body `Dock`.
3. Bottom chamfer (this is the shadow line that makes the base float):
   - Orbit so you see the underside (drag the ViewCube to **BOTTOM**, then tilt a little).
   - **SOLID** > **MODIFY** > **Chamfer**.
   - Click the bottom outer edge loop (one click picks the whole loop of 4 edges: 2 straight, 2 arcs).
   - **Chamfer type**: Equal distance. **Distance**: `base_chamfer`. Click **OK**.

Check:
- **INSPECT** > **Measure**, click the top face of the base. Area = **19,853.98 mm^2** (pi x 50^2 + 120 x 100).
- Right-click **Dock** in the browser > **Properties**. Volume is about **434,300 mm^3**
  (436,788 for the plain slab, minus about 2,465 for the chamfer).
- Height from ground to top face: **22.00**.

4. **File** > **Save** (comment: `Step 2 base`).

---

## Step 3. Watch post (left)

1. **Create Sketch** > click the **top face** of the base.
2. **CREATE** > **Circle** > **Center Diameter Circle**.
   Centre: rough point (-55, -15) (left half, a little to the front). Any size.
3. Dimensions (D):
   - Circle: type `post_d`. Expected **35.50**.
   - Click the origin, then the circle centre, place the dimension **above** (horizontal distance).
     Type `pods_x`. Expected **55.00**.
   - Click the origin, then the circle centre, place it to the **side** (vertical distance).
     Type `-front_y`. Expected **15.00**.
   Note: Fusion sketch dimensions are distances, always positive. Which side of the origin the centre
   sits on comes from where you clicked it. So `pods_x` (55) puts it 55 left, because you clicked left;
   `-front_y` turns -15 into 15. If a dimension flips the point across the origin, press Ctrl+Z and drag
   the centre back to the right side before you add the dimension again.

Check: circle is black, centre is left of and in front of the origin.

4. **FINISH SKETCH**. Rename the sketch `Watch post`.
5. **Extrude**: profile = the circle. **Distance**: `post_h - base_t`. **Operation**: Join.
   Expected distance **55.75**. Click **OK**.
6. Round the top: **MODIFY** > **Fillet**, click the top circular edge of the post.
   **Radius**: `3 * fillet_r` (6.00). Click **OK**.

Check: Measure from the ground (XY plane) to the top flat of the post = **77.75**
(`post_h`). The fillet lowers the flat edge ring to 71.75.

7. **File** > **Save** (comment: `Step 3 watch post`).

---

## Step 4. AirPods cradle, well and plug shaft (right)

### 4a. Cradle block
1. **Create Sketch** > top face of the base.
2. **CREATE** > **Rectangle** > **Center Rectangle**.
   Centre: rough point (55, -15). Corner: drag out about 70 x 30.
3. Dimensions (D):
   - Top edge (X length): `cradle_l`. Expected **69.60**.
   - Side edge (Y length): `cradle_t`. Expected **30.70**.
   - Origin to rectangle centre point, horizontal: `pods_x` (55.00).
   - Origin to rectangle centre point, vertical: `-front_y` (15.00).
4. If the top and bottom edges are not already horizontal, add **Horizontal/Vertical** to one long edge.

Check: fully constrained (black). The cradle sits as a mirror of the post about the origin.

5. **FINISH SKETCH**. Rename `Cradle`.
6. **Extrude**: profile = the rectangle. **Distance**: `pods_top_z - base_t`. **Join**.
   Expected **23.10**. **OK**.
7. **MODIFY** > **Fillet**: click the 4 vertical corner edges of the cradle. **Radius**: `2 * wall` (8.00). **OK**.

### 4b. Well for the AirPods case
1. **Create Sketch** > top face of the cradle.
2. **Center Rectangle**, centre on the cradle centre (rough point (55, -15)).
3. Dimensions: X length `well_l` (**61.60**), Y length `well_t` (**22.70**),
   origin to centre: horizontal `pods_x`, vertical `-front_y`.
4. **FINISH SKETCH**. Rename `AirPods well`.
5. **Extrude**: profile = the inner rectangle. **Distance**: `-pods_well_d` (cut downward).
   **Operation**: Cut. Expected **-15.00**. **OK**.
6. **Fillet** the 4 vertical edges inside the well: **Radius**: `2 * wall` (8.00).
   (A pocket corner sharper than the case corner leaves a small gap at each corner, so the case drops in.
   A pocket corner rounder than the case would collide with it. The case corner radius is not in the
   model; 8 is an estimate, so test-fit with a print before the final part.)

Check: Measure from the ground to the well floor = **30.10** (`pods_floor_z`).
Wall between well and cradle outside = **4.00** on all four sides.

### 4c. USB-C plug shaft
1. **Create Sketch** > the well floor.
2. **Center Rectangle** centred on the well centre.
3. Dimensions: X length `plug_hole_w` (**12.65**), Y length `plug_hole_t` (**6.80**),
   origin to centre: horizontal `pods_x`, vertical `-front_y`.
4. **FINISH SKETCH**. Rename `Plug shaft`.
5. **Extrude**: profile = the small rectangle. **Extent**: **All**, direction down. **Cut**. **OK**.

Check: look from **BOTTOM**: a 12.65 x 6.80 slot goes right through the base under the cradle.
The floor height is the sum of what sits under it: plug overmould `plug_l - plug_tip` (14.00),
plus the cable bend `bend_r` (13.80), plus half the cable `cable_d / 2` (2.30) = 30.10.
Only the metal tip (`plug_tip`, 6.65) stands above the floor, into the AirPods port.

6. **File** > **Save** (comment: `Step 4 AirPods cradle`).

---

## Step 5. Stem (leans back 15 degrees)

The stem's front face is the pad's back plane. The stem sits fully behind it.

1. **Create Sketch** > click the **YZ** plane (the side plane). Look from **RIGHT** on the ViewCube:
   front of the dock is on your left, back on your right.
2. Get the base top line into the sketch: **CREATE** > **Project / Include** > **Intersect**.
   Click the **Dock** body. Fusion draws the outline where the body cuts the YZ plane (purple).
   Close the dialog.
3. **CREATE** > **Line**. Draw 4 lines as one closed shape:
   - Point A: on the top edge of the purple base outline, rough point Y = 10 (just behind the origin).
   - Point B: up and slightly right, rough point Y = 38, Z = 127 (this is the front edge, leaning back).
   - Point C: a little right of B, rough point Y = 50, Z = 124.
   - Point D: back down onto the base top line, rough point Y = 22.
   - Back to A.
4. **CREATE** > **Line**: draw a short vertical construction line up from A
   (select it > **Sketch Palette** > **Construction**). This is the angle reference.
5. Constraints:
   - **Coincident**: A on the purple base top line. D on the purple base top line.
   - **Parallel**: line A-B and line D-C.
   - **Perpendicular**: line B-C and line A-B.
   - **Vertical**: the construction line.
6. Dimensions (D):
   - Angle: click the construction line, then line A-B. Type `pad_tilt`. Expected **15.0 deg**.
   - Length of A-B: `stem_len`. Expected **108.50**.
   - Distance between A-B and D-C (click both lines): `stem_t`. Expected **12.00**.
   - Horizontal distance origin to A: `stem_y`. Expected **10.00** (A is behind the origin).

Check: fully constrained. Measure point B to the XY plane: **126.805** (`pad_z`).
Point B horizontal distance from origin: **38.082** (`pad_y`). B is the pad centre.

7. **FINISH SKETCH**. Rename `Stem profile`.
8. **Extrude**: profile = the 4-sided shape.
   **Direction**: Symmetric. **Measurement**: Whole Length. **Distance**: `stem_w` (**22.00**).
   **Operation**: Join. **OK**.

Check: the stem stands on the base, 22 wide, leaning back. From **FRONT** it is centred on the origin.
From **RIGHT** its front face makes 15 deg with vertical.

9. **File** > **Save** (comment: `Step 5 stem`).

---

## Step 6. MagSafe pad and puck pocket

### 6a. Pad disc
1. **Create Sketch** > click the **front face of the stem** (the leaning face, facing front).
2. **CREATE** > **Circle** > **Center Diameter Circle**. Centre: click near the middle of the
   **top edge** of that face. Any size, about 60.
3. Constraints: **Midpoint**: the circle centre, then the top edge of the stem front face
   (if the edge is not in the sketch, first **Project / Include** > **Project** that edge).
4. Dimension (D): circle diameter `pad_d`. Expected **63.40**.

Check: fully constrained. The circle centre is point B from step 5.

5. **FINISH SKETCH**. Rename `Pad`.
6. **Extrude**: profile = the circle (pick the full circle region; if Fusion splits it into
   two regions where it crosses the stem face edge, Shift-click both).
   **Distance**: `pad_t`, pointing **forward** (away from the stem). Expected **7.50**.
   **Operation**: Join. **OK**.

Check: from **RIGHT**, the pad is a 7.50 thick disc in front of the stem top, leaning 15 deg.
Its lower half covers the top of the stem; nothing of the stem shows in front of the pad.

### 6b. Puck pocket
1. **Create Sketch** > click the **front face of the pad**.
2. **Center Diameter Circle**, centre near the pad centre.
3. Constraints: **Concentric**: new circle and the pad outer edge.
4. Dimension: diameter `puck_pocket_d`. Expected **55.70**.
5. **FINISH SKETCH**. Rename `Puck pocket`.
6. **Extrude**: profile = the inner circle. **Distance**: `-puck_t` (into the pad). **Cut**.
   Expected **-4.50**. **OK**.

Check:
- Measure pocket floor to pad back face: **3.00** (`pad_skin`).
- Ring of pad around the pocket: (63.40 - 55.70) / 2 = **3.85** wide.
- Measure pocket floor centre to the XY plane: about **127.6** (pad_z plus the 3 mm skin times sin 15 deg).
  If you get 126.805 you measured the back face; that is fine too.

7. **File** > **Save** (comment: `Step 6 pad`).

End of Part 1. You now have the full silhouette that matches the concept renders:
pill base, watch post left, AirPods cradle right, leaning stem and floating pad.

Not yet done (Parts 2 to 4): watch puck pocket and chin rest, open cable grooves (pad, stem, post),
edge fillets, steel plate pocket, underside cable channels and back exit, foot pockets,
appearances, renders, drawing and export.
