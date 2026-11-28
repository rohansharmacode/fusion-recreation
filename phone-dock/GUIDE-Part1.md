# Part 1: Main body (steps 0 to 7)

Do Part 0 first (files in place, basics read). Each numbered line is one action.
"B4" etc. point to the basics in Part 0 if you forget how.

Coordinates: X = left to right, Y = front to back (+Y is the back), Z = up.
Front of the dock (where the watch and AirPods face) is -Y.

Status: not yet run in Fusion. If a **Check** value differs, stop and send me the number you see.

---

## Step 0. Preferences, new design, parameters

### 0.1 Preferences (before the new design)
1. Click your initials or profile icon at the top right of the Fusion window.
2. Click **Preferences**.
3. In the left list click **General**, then **Design**.
4. Find **Default modeling orientation**. Choose **Z up**.
5. In the left list click **Default Units**, then **Design**.
6. Set **Default units for new design** to **Millimeter**.
7. Click **Apply**, then **OK**.

### 0.2 New design
1. Click **File** (top left icon with the page) > **New Design**. A new tab "Untitled" opens.
2. Look at the bottom of the screen. You should see the timeline (play buttons and an empty strip).
3. No timeline? In the browser, right-click the top item ("Untitled") > **Capture Design History**.
4. Click the ViewCube corner between **FRONT**, **RIGHT** and **TOP** to get a 3D view.
   Check: the blue Z axis points up.

### 0.3 Save it
1. Press **Ctrl+S**.
2. **Name**: `3-in-1 Dock floating pad`.
3. **Location**: click the arrow and choose your coursework project folder.
4. Click **Save**.
   (Do not reuse the old wedge design. Its features use parameters this script deletes.)

### 0.4 Run the parameter script
1. Click the **UTILITIES** tab.
2. **ADD-INS** panel > **Scripts and Add-Ins** (or press **Shift+S**).
3. Type `Phone` in the search box.
4. Click the **PhoneStandParameters** name once. The right side shows its details: check the path
   ends in `API\Scripts\PhoneStandParameters` (your new copy, not an old one).
5. Make sure your new design is the open tab behind the dialog (the script adds to the active design).
6. Click the **▶** arrow in the **Run** column of that row. (Older Fusion: a **Run** button.)
7. Wait 2 to 5 seconds. A message box appears.

Check: the message says
`Added 100, updated 0 (total 100 parameters).`
and below it `All derived values match.` There is no line starting `CHECK FAILED` or `MISMATCH`.

8. Click **OK** on the message.
9. Click **Close** on the Scripts and Add-Ins dialog.

If you see `MISMATCH`, take a screenshot of the whole message and send it to me. Do not carry on.

### 0.5 Look at the parameters
1. Click the **SOLID** tab.
2. **MODIFY** panel > **Change Parameters** (the icon with "fx").
3. In the dialog, click the small arrow next to **User Parameters** to open it.
4. About 100 rows. Starred rows (filled star on the left) are the 23 driving values.
5. Find these rows and check the **Value** column:
   - `pad_z` = 126.805 mm
   - `pad_y` = 38.082 mm
   - `stem_len` = 108.502 mm
   - `post_h` = 77.75 mm
   - `pods_top_z` = 45.10 mm
   - `cam_gap` = 1.505 mm
6. Click **OK** to close.
7. **Ctrl+S**, description `Step 0 parameters`, **OK**.

---

## Step 1. Base outline sketch (pill shape)

### 1.1 Start the sketch
1. **SOLID** > **CREATE** > **Create Sketch**.
2. Three orange planes appear at the origin. Click the flat, horizontal one (**XY**, the ground).
3. The view turns to look down from the top. The **SKETCH** tab opens.

### 1.2 Draw the slot
1. In the **SKETCH** tab: **CREATE** > click the small arrow under **Slot** > **Center to Center Slot**.
2. Click once at rough point (-60, 0) (left of the origin, on the red X axis).
3. Move right along the X axis and click at rough point (60, 0).
4. Move the mouse up and click when the slot is roughly 100 wide (top edge near Y = 50).
5. Press **Esc**.
6. You now have 2 straight lines, 2 half-circle arcs, and a dashed centre line between the arc centres.

### 1.3 Constrain it
1. **CONSTRAINTS** panel > **Horizontal/Vertical**.
2. Click the dashed centre line. It snaps level.
3. Press **Esc**.
4. **CONSTRAINTS** > **Midpoint**.
5. Click the dashed centre line, then click the origin (the dot where the red and green axes cross).
6. The slot moves so it is centred on the origin. Press **Esc**.

### 1.4 Dimension it
1. Press **D**.
2. Click the dashed centre line.
3. Move the mouse up a little and click to place the dimension.
4. In the box type `base_l - base_w` and press **Enter**. Expected: **120.00**.
5. Still in the dimension tool, click the right-hand arc (the curve itself, not its centre).
6. Move out to the right and click to place.
7. If it shows a diameter (Ø), right-click before placing and choose **Radius**.
8. Type `base_r`, press **Enter**. Expected: **R50.00**.
9. Press **Esc**.

Check:
- All lines are black.
- Drag any line: nothing moves.
- Overall length end to end is 220 (120 + 50 + 50).

### 1.5 Finish
1. Click **FINISH SKETCH**.
2. Browser > open **Sketches** > rename `Sketch1` to `Base outline`.

---

## Step 2. Base body and bottom chamfer

### 2.1 Extrude the base
1. Press **E**.
2. Click inside the pill shape. It shades blue.
3. **Direction**: One Side.
4. **Extent Type**: Distance.
5. **Distance**: type `base_t`, press **Tab**. Expected 22.00. The preview must grow **up**.
   If it grows down, click the flip arrow.
6. **Operation**: New Body.
7. Click **OK**.

### 2.2 Rename the body
1. Browser > open **Bodies**.
2. Rename `Body1` to `Dock`.

### 2.3 Bottom chamfer (shadow line)
1. Click the **BOTTOM** face of the ViewCube, then Shift + middle-drag a little so you see the bottom edge.
2. **SOLID** > **MODIFY** > **Chamfer**.
3. Click the outer edge around the bottom face. One click should select the whole loop
   (2 straight edges and 2 curved ones turn blue). If only one turns blue, click the other 3.
4. **Chamfer Type**: Equal distance.
5. **Distance**: type `base_chamfer`. Expected 3.00.
6. Click **OK**.
7. Click the house icon next to the ViewCube.

Check:
1. Press **I**. Click the top face of the base once. **Area** reads **19853.982 mm^2**. Close.
2. Browser: right-click `Dock` > **Properties**. **Volume** is about **434,300 mm^3**. Close.

3. **Ctrl+S**, description `Step 2 base`.

---

## Step 3. Watch post (left)

### 3.1 Sketch the circle
1. **Create Sketch**.
2. Click the **top face** of the base.
3. **CREATE** > **Circle** > **Center Diameter Circle**.
4. Click at rough point (-55, -15): left half of the base, a little toward the front
   (in the top view the front is the long edge nearest the bottom of your screen).
5. Move out and click to make a circle about 35 across.
6. Press **Esc**.

### 3.2 Dimension
1. **D** > click the circle > place > type `post_d` > **Enter**. Expected **35.50**.
2. Click the origin point, then the circle's centre. Move the mouse **up** (horizontal dimension) and click.
   Type `pods_x`, **Enter**. Expected **55.00**.
3. Click the origin, then the circle centre again. Move the mouse **left** (vertical dimension) and click.
   Type `-front_y`, **Enter**. Expected **15.00**.
4. **Esc**.

Check: circle is black. Its centre is left of the origin and toward the front.
(If it jumped right or back: Ctrl+Z, drag the circle back, redo the dimension.)

### 3.3 Finish and extrude
1. **FINISH SKETCH**. Rename the sketch `Watch post`.
2. Press **E**.
3. Click inside the circle (only the circle area should be blue).
4. **Distance**: `post_h - base_t`. Expected **55.75**. Preview goes up.
5. **Operation**: Join.
6. **OK**.

### 3.4 Round the top
1. Press **F**.
2. Click the circular edge at the top of the post.
3. **Radius**: `3 * fillet_r`. Expected 6.00.
4. **OK**.

Check: **I** > click the top flat face of the post > click **Origin** > **XY** in the browser.
Distance **77.750**.

5. **Ctrl+S**, `Step 3 watch post`.

---

## Step 4. AirPods cradle (right)

### 4.1 Cradle block sketch
1. **Create Sketch** > click the top face of the base.
2. **CREATE** > **Rectangle** > **Center Rectangle**.
3. Click rough point (55, -15) (right half, toward the front).
4. Move out and click when it is roughly 70 wide and 30 deep.
5. **Esc**.
6. **D**:
   - the back long edge > place above > `cradle_l` > Enter. Expected **69.60**.
   - a short side edge > place beside > `cradle_t` > Enter. Expected **30.70**.
   - origin, then the rectangle's centre point > move up > place > `pods_x`. Expected 55.00.
   - origin, then the centre point > move left > place > `-front_y`. Expected 15.00.
7. **Esc**.
8. If any edge is still blue: **CONSTRAINTS** > **Horizontal/Vertical** > click one long edge.

Check: all black. It mirrors the post position (right side, front).

### 4.2 Extrude the cradle
1. **FINISH SKETCH**. Rename `Cradle`.
2. **E** > click inside the rectangle.
3. **Distance**: `pods_top_z - base_t`. Expected **23.10**.
4. **Operation**: Join. **OK**.

### 4.3 Round the cradle corners
1. **F** > click the 4 vertical corner edges of the cradle (orbit to reach the back two).
2. **Radius**: `2 * wall` (8.00). **OK**.

### 4.4 Well for the AirPods case
1. **Create Sketch** > click the top face of the cradle.
2. **Center Rectangle** > click near the middle of the cradle top > drag out about 60 x 22 > click > **Esc**.
3. **D**:
   - long edge: `well_l` (**61.60**)
   - short edge: `well_t` (**22.70**)
   - origin to centre point, horizontal: `pods_x`
   - origin to centre point, vertical: `-front_y`
4. **FINISH SKETCH**. Rename `AirPods well`.
5. **E** > click inside the inner rectangle only.
6. **Distance**: `-pods_well_d` (minus sends it down). Expected -15.00.
7. **Operation**: Cut. **OK**.
8. **F** > click the 4 vertical edges inside the well > **Radius** `2 * wall` (8.00) > **OK**.

Check:
- **I** > click the well floor > click **Origin** > **XY**: **30.100** (`pods_floor_z`).
- **I** > click the inside wall of the well and the outside wall of the cradle on the same side: **4.000**.

### 4.5 USB-C plug shaft
1. **Create Sketch** > click the well floor.
2. **Center Rectangle** near the middle of the floor, about 12 x 7.
3. **D**: long edge `plug_hole_w` (**12.65**), short edge `plug_hole_t` (**6.80**),
   origin to centre: horizontal `pods_x`, vertical `-front_y`.
4. **FINISH SKETCH**. Rename `Plug shaft`.
5. **E** > click inside the small rectangle.
6. **Extent Type**: **All**. The arrow must point **down**.
7. **Operation**: Cut. **OK**.

Check: **BOTTOM** on the ViewCube: a 12.65 x 6.80 slot goes through the base under the cradle.
House icon to return.

8. **Ctrl+S**, `Step 4 AirPods cradle`.

---

## Step 5. Stem

### 5.1 Sketch the stem side profile
1. **Create Sketch** > click the **YZ** plane (the vertical plane that runs front to back).
2. Click **RIGHT** on the ViewCube (the sketch stays active). Front of the dock is now on your left.
3. **CREATE** > **Project / Include** > **Intersect**.
4. Click the `Dock` body. A purple outline appears: the base, post and cradle cut through the middle.
   Click **OK**.
5. **CREATE** > **Line**. Draw one closed shape of 4 lines, clicking in this order:
   1. Point A: on the top edge of the purple base outline, just right of the origin (Y about 10).
      Wait for the small "on line" snap symbol before clicking.
   2. Point B: up and slightly right, rough Y = 38, Z = 127.
   3. Point C: a bit right and a bit down from B, rough Y = 50, Z = 124.
   4. Point D: down onto the purple base top line, rough Y = 22. Snap to the line.
   5. Click point A again to close the shape.
6. **Esc**.
7. **Line**: from point A draw a short line straight up (about 30 long). **Esc**.
8. Click that short line, press **X**. It turns dashed (construction).

### 5.2 Constrain the profile
1. **Coincident**: click point A, then the purple base top line (skip if it already shows the symbol).
2. **Coincident**: point D, then the purple base top line.
3. **Parallel**: line A-B, then line D-C.
4. **Perpendicular**: line B-C, then line A-B.
5. **Horizontal/Vertical**: the dashed construction line.
6. **Esc**.

### 5.3 Dimension the profile
1. **D** > click the dashed line, then line A-B > place the angle between them > `pad_tilt` > Enter.
   Expected **15.00 deg**.
2. Line A-B > place > `stem_len` > Enter. Expected **108.50**.
3. Line A-B, then line D-C > place > `stem_t` > Enter. Expected **12.00**.
4. Origin, then point A > move up (horizontal) > place > `stem_y` > Enter. Expected **10.00**.
5. **Esc**.

Check:
- All 4 lines black.
- **I** > point B > **Origin** > **XY**: **126.805** (`pad_z`).
- **I** > point B > **Origin** > **XZ**: **38.082** (`pad_y`).

### 5.4 Extrude the stem at its foot width
1. **FINISH SKETCH**. Rename `Stem profile`.
2. **E** > click inside the 4-sided shape.
3. **Direction**: **Symmetric**.
4. **Measurement**: **Whole Length**.
5. **Distance**: `stem_w_foot`. Expected **32.00**.
6. **Operation**: Join. **OK**.

Check: **FRONT**: the stem is centred, 32 wide. **RIGHT**: it leans back.

### 5.5 Taper sketch (32 at the bottom, 22 at the top)
1. **Create Sketch** > click the **XZ** plane (the vertical plane facing the front).
2. Click **FRONT** on the ViewCube.
3. **Line** from the origin straight up about 140. **Esc**. Click it, press **X**.
4. **Line**: a closed 4-sided shape on the **right** of the stem:
   1. E: rough (11, 127), near the top right of the stem.
   2. F: rough (16, 22), at the right foot of the stem, on the base top.
   3. G: rough (20, 22).
   4. H: rough (20, 127).
   5. Back to E. **Esc**.
5. **Horizontal/Vertical** on line F-G, line E-H and line G-H.
6. **D**:
   - E to the construction line (click E, then the line), horizontal: `stem_w / 2` (**11.00**).
   - F to the construction line, horizontal: `stem_w_foot / 2` (**16.00**).
   - origin to F, vertical: `base_t` (**22.00**).
   - origin to E, vertical: `pad_z` (**126.805**).
   - line F-G: `4`.
   - line E-H: `9`.
7. **CREATE** > **Mirror**. **Objects**: the 4 lines of the shape. **Mirror Line**: the construction line. **OK**.

Check: fully constrained; two thin slivers either side of the stem.

8. **FINISH SKETCH**. Rename `Stem taper`.

### 5.6 Cut the taper
1. **E** > click the right sliver, Shift-click the left sliver.
2. **Direction**: Symmetric. **Extent Type**: **All**.
3. **Operation**: Cut. **OK**.

Check: **FRONT**: the stem is 32.00 wide at the base and 22.00 at the top. Post and cradle untouched.

4. **Ctrl+S**, `Step 5 stem`.

---

## Step 6. Hub, pad and puck pocket

### 6.1 Sketch the hub and pad circles
1. **Create Sketch** > click the **front face of the stem** (the long leaning face pointing to the front).
2. **CREATE** > **Project / Include** > **Project** > click the **top edge** of that face > **OK**.
3. **Center Diameter Circle** > click near the middle of that top edge > drag to about 38 > click.
4. **Center Diameter Circle** again > click the **same centre point** (it snaps) > drag to about 63 > click. **Esc**.
5. **Midpoint**: the circle centre point, then the projected top edge.
6. **D**: small circle `hub_d` (**38.04**), big circle `pad_d` (**63.40**).

Check: both circles black, centred on the top edge of the stem face. That centre is point B, the pad centre.

7. **FINISH SKETCH**. Rename `Hub and pad`.

### 6.2 Hub (behind the pad)
1. **E** > click inside the small circle (if the stem edges split it into pieces, Shift-click every piece
   inside the small circle).
2. **Distance**: `hub_t` (12.00), pointing **backward** into the stem. Use the flip arrow if needed.
3. **Operation**: Join. **OK**.

Check: **BACK**: a round hub at the top of the stem, flush with the stem back.

### 6.3 Pad (in front)
1. Browser > **Sketches** > click the eye next to `Hub and pad` to show it.
2. **E** > Shift-click every region inside the **big** circle (the ring and the inner pieces).
3. **Distance**: `pad_t` (7.50), pointing **forward** (away from the stem).
4. **Operation**: Join. **OK**.
5. Click the eye next to `Hub and pad` again to hide it.

Check: **RIGHT**: a 7.50 thick disc in front of the stem top, leaning 15 degrees.
No part of the stem shows in front of it.

### 6.4 Puck pocket
1. **Create Sketch** > click the **front face of the pad**.
2. **Center Diameter Circle** near the pad centre, about 55 > **Esc**.
3. **Concentric**: the new circle, then the pad's outer edge.
4. **D** > new circle > `puck_pocket_d` (**55.70**).
5. **FINISH SKETCH**. Rename `Puck pocket`.
6. **E** > click inside the new circle.
7. **Distance**: `-puck_t` (into the pad). Expected -4.50.
8. **Operation**: Cut. **OK**.

Check: **I** > pocket floor > pad back face (orbit to click it): **3.000** (`pad_skin`).
The ring left around the pocket is 3.85 wide.

9. **Ctrl+S**, `Step 6 hub and pad`.

---

## Step 7. Soft edges

Do each row as its own Fillet: press **F**, click the edges, type the radius, **OK**.
Then if one fails, you know which.

| # | Click these edges | Radius to type | Shows |
|---|---|---|---|
| 7.1 | The 4 long edges of the stem (2 at the front, 2 at the back) | `stem_r` | 4.00 |
| 7.2 | The edge loop where the stem meets the base top | `foot_blend_r` | 8.00 |
| 7.3 | The back circular edge of the hub | `soft_r` | 3.00 |
| 7.4 | Pad back rim circle and pad front outer rim circle | `fillet_r` | 2.00 |
| 7.5 | The circle where the watch post meets the base top | `soft_r` | 3.00 |
| 7.6 | The loop where the cradle meets the base top | `soft_r` | 3.00 |
| 7.7 | The outer top edge loop of the cradle (not the well edge) | `soft_r` | 3.00 |
| 7.8 | The outer top edge loop of the base (the pill outline) | `soft_r` | 3.00 |

Tips:
- 7.1: if one click selects more than you want, turn off **Tangent Chain** in the Fillet dialog.
- 7.2: if Fusion shows an error, try `foot_blend_r - 2` to see if 6.00 works, then tell me.
  Do not leave a plain number in; I will change the parameter.
- Leave the bottom chamfer from step 2 as it is.

Check: orbit all round. No sharp outer edge except the bottom chamfer and the pocket and well rims
(those get small rounds in Part 2). Compare with concept views 01 and 07.

**Ctrl+S**, `Step 7 soft edges`. Part 1 is done. Next: `GUIDE-Part2.md`.
