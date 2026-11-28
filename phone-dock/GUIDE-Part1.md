# Floating-pad 3-in-1 dock: Fusion guide, Part 1 (steps 0 to 7)

Part 1 builds the main body: parameters, pill base, watch post, AirPods cradle, tapered stem, hub,
MagSafe pad and soft edges. Then Part 2 (watch pocket, chin rest, cable paths), Part 3 (underside: plate pocket, channels,
exit, feet) and Part 4 (materials, renders, drawing, export). Start from `BUILD.md`.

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
`Added 100, updated 0 (total 100 parameters).` and `All derived values match.`
No "CHECK FAILED" line.

3. **SOLID** > **MODIFY** > **Change Parameters**. Expand **User Parameters**.

Check: 100 rows, 23 starred (the star column on the left). Spot values:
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
   **Direction**: Symmetric. **Measurement**: Whole Length. **Distance**: `stem_w_foot` (**32.00**).
   **Operation**: Join. **OK**.
   (It starts at the foot width. Step 5b trims the sides to the taper.)

Check: the stem stands on the base, 32 wide, leaning back. From **FRONT** it is centred on the origin.
From **RIGHT** its front face makes 15 deg with vertical.

### 5b. Taper the stem (32 wide at the base, 22 at the pad)
1. **Create Sketch** > click the **XZ** plane (the front plane). Look from **FRONT**.
2. Right side: **CREATE** > **Line**, one closed 4-sided shape:
   - E: rough point (11, 127) (top, at the pad centre height).
   - F: rough point (16, 22) (on the base top, at the stem foot corner).
   - G: rough point (20, 22).
   - H: rough point (20, 127). Back to E.
3. Constraints: **Horizontal/Vertical** on F-G and E-H (horizontal) and G-H (vertical).
   Draw a vertical construction line from the origin up (the centre line).
4. Dimensions (D):
   - E to the centre line, horizontal: `stem_w / 2` (**11.00**).
   - F to the centre line, horizontal: `stem_w_foot / 2` (**16.00**).
   - F to the origin, vertical: `base_t` (**22.00**).
   - E to the origin, vertical: `pad_z` (**126.805**).
   - F to G: `4` (just a margin so the cut clears the side face). E to H horizontal: `9`.
5. **CREATE** > **Mirror**: objects = the 4 lines, mirror line = the construction centre line.

Check: fully constrained. Two thin slivers, one each side, outside a 32-to-22 trapezoid.

6. **FINISH SKETCH**. Rename `Stem taper`.
7. **Extrude**: profiles = both slivers (Shift-click). **Direction**: Symmetric.
   **Extent**: All. **Operation**: Cut. **OK**.

Check: from **FRONT**, the stem is 32.00 wide where it meets the base and 22.00 at the top.
Post and cradle are untouched (they are more than 20 mm from the centre line).

9. **File** > **Save** (comment: `Step 5 stem`).

---

## Step 6. Hub, MagSafe pad and puck pocket

### 6a. Hub (round boss behind the pad, the stem grows out of it)
1. **Create Sketch** > click the **front face of the stem** (the leaning face, facing front).
2. **CREATE** > **Circle** > **Center Diameter Circle**. Centre: click near the middle of the
   **top edge** of that face.
3. Constraints: **Midpoint**: the circle centre, then the top edge of the stem front face
   (if the edge is not in the sketch, first **Project / Include** > **Project** that edge).
4. Dimension (D): diameter `hub_d`. Expected **38.04**.
5. Also draw the pad circle now, same centre: **Center Diameter Circle**, click the same centre
   point (it snaps). Dimension: `pad_d`. Expected **63.40**.

Check: fully constrained. Both circles centre on point B from step 5.

6. **FINISH SKETCH**. Rename `Hub and pad`.
7. **Extrude**: profile = the inner circle (hub_d) region(s). **Distance**: `hub_t`, pointing
   **backward** (into and behind the stem). Expected **12.00**. **Operation**: Join. **OK**.

Check: from **BACK**, a 38.04 round hub sits at the top of the stem, flush with the stem back.

### 6b. Pad disc
1. In the browser, click the eye of `Hub and pad` to show the sketch again.
2. **Extrude**: profile = the ring between the two circles **and** the inner circle
   (Shift-click every region inside the 63.40 circle).
   **Distance**: `pad_t`, pointing **forward** (away from the stem). Expected **7.50**.
   **Operation**: Join. **OK**.
3. Hide the sketch again.

Check: from **RIGHT**, the pad is a 7.50 thick disc in front of the stem top, leaning 15 deg.
Nothing of the stem shows in front of the pad.

### 6c. Puck pocket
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

7. **File** > **Save** (comment: `Step 6 hub and pad`).

---

## Step 7. Soft edges (fillets that blend into the surfaces)

Order matters: Fusion fillets best from small, local edges to big edge loops.
Use **SOLID** > **MODIFY** > **Fillet** for each line below, one Fillet feature per line,
so a failure is easy to find in the timeline. Set **Tangent chain** on (default).

| # | Edges to click | Radius | Value |
|---|---|---|---|
| 7.1 | The 4 long edges of the stem (front 2, back 2) | `stem_r` | 4.00 |
| 7.2 | The edge loop where the stem meets the base top | `foot_blend_r` | 8.00 |
| 7.3 | The rear circular edge of the hub | `soft_r` | 3.00 |
| 7.4 | Pad back rim and pad front outer rim (2 circles) | `fillet_r` | 2.00 |
| 7.5 | Where the watch post meets the base top (1 circle) | `soft_r` | 3.00 |
| 7.6 | Where the cradle meets the base top (1 loop) | `soft_r` | 3.00 |
| 7.7 | Cradle top outer edge loop (not the well edge) | `soft_r` | 3.00 |
| 7.8 | Base top outer edge loop (the pill outline) | `soft_r` | 3.00 |

Notes:
- 7.2: if Fusion says the fillet fails, the hub or taper cut left a tiny face at the foot.
  Try `foot_blend_r - 2` (6.00) to see if it passes, then tell me; do not leave a typed number in.
- 7.4: the pad front rim ring is only 3.85 wide; 2.00 leaves 1.85 of flat face round the pocket.
- Do not fillet the bottom chamfer from step 2: it stays a crisp shadow line.
- The post top already has its 6.00 round from step 3.

Check: orbit round the model. No sharp outer edge is left except the bottom chamfer and the
pocket and well openings (those get small fillets in Part 2). The silhouette should match
the concept renders, including view 07 (rear three-quarter).

**File** > **Save** (comment: `Step 7 soft edges`).

End of Part 1. You now have the full body that matches the concept renders:
pill base, watch post left, AirPods cradle right, tapered stem with hub, floating pad, soft edges.

Not yet done (Parts 2 to 4): watch puck pocket and chin rest, open cable grooves (pad, stem, post),
small fillets on pocket and well openings, steel plate pocket, underside cable channels and back exit,
foot pockets, appearances, renders, drawing and export.
