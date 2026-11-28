# Floating-pad 3-in-1 dock: Fusion guide, Part 4 (steps 18 to 23)

Part 4: steel plate body, simple reference bodies for the renders, materials, renders,
the drawing and the exports.

Coursework rule: do not insert phone, watch or AirPods models from other files. Step 19 models
simple stand-ins from the same parameters instead.

Status: not yet run in Fusion. Menu names below are from current Fusion; material and
appearance names change between versions, so use the search words given.

---

## Step 18. Steel plate body

1. **Create Sketch** > the floor of the plate pocket (look from **BOTTOM**).
2. **Project / Include** > **Project**: the 4 pocket floor edges.
3. **CREATE** > **Offset**: select the projected loop, distance `clearance` (**0.50**) inward.
   (Or: **Center Rectangle** `plate_l` x `plate_w`, centre on the projected loop's centre.)
4. **FINISH SKETCH**. Rename `Plate`.
5. **Extrude**: the inner rectangle, **Distance** `plate_t` (**12.00**) down (toward the table).
   **Operation**: **New Body**. Rename the body `Steel plate`.

Check: plate is 70.00 x 34.00 x 12.00 and stops 0.50 short of the base bottom.

---

## Step 19. Reference bodies for renders (from parameters)

Make each a **New Body** and put them in a browser folder: right-click **Bodies** >
**New Folder**, name `Reference (not printed)`, drag them in.

1. **Phone**: **Create Sketch** on the pad front face. **Center Rectangle**, centre on the pad
   centre (**Concentric**/Coincident with the pocket centre), `phone_h` (**149.61**) wide,
   `phone_w` (**71.45**) tall, long side horizontal (landscape). **Fillet** the 4 sketch corners
   `phone_corner_r` (12.80). **Extrude** `phone_t` (**8.25**) forward, **New Body**, name
   `iPhone 16 Pro (ref)`. **Fillet** its front and back edge loops `phone_edge_r` (2.30).
2. **MagSafe puck**: sketch on the puck pocket floor, circle `puck_d` (**55.40**) concentric.
   **Extrude** `puck_t` (**4.50**) forward, **New Body**, `MagSafe puck (ref)`.
3. **Watch puck**: sketch on the watch pocket floor, circle `watch_d` (**27.50**) concentric.
   **Extrude** `watch_t` (**7.00**) forward, **New Body**, `Watch puck (ref)`.
4. **AirPods case**: sketch on the well floor, **Center Rectangle** `pods_w` x `pods_t`
   (**60.60 x 21.70**) centred on the well. **Extrude** `pods_h` (**45.20**) up, **New Body**,
   `AirPods Pro 2 (ref)`. **Fillet** its 4 vertical edges 8.00 (`2 * wall`) and top loop 5.00.

Check: with the phone body showing, look from **FRONT**: the picture matches concept view 02,
phone bottom 14.5 above the watch post and 17.0 above the AirPods case.

---

## Step 20. Materials and appearances

### 20a. Physical material (for mass)
1. Right-click `Dock` > **Physical Material**. Search `PLA` (if not listed, `ABS`). Drag it onto `Dock`.
2. Same for `Steel plate`: search `Steel`.
3. Right-click `Steel plate` > **Properties**.

Check: plate volume **28,560 mm^3**, mass about **224 g** (7.85 g/cm^3).

### 20b. Appearance (for renders)
**SOLID** > **MODIFY** > **Appearance** (A).
1. **Apply to: Bodies/Components**. Search `matte` and drag a matte off-white or warm grey plastic
   onto `Dock` (the Chalk look in the renders).
2. **Apply to: Faces**. Search `anodized`, drag a grey anodized aluminium onto the stem faces,
   the hub and the pad rim and back (the two-tone in the renders). Leave the base, post and cradle matte.
3. `Steel plate`: search `steel satin`. Phone: search `glass` for the screen face and `titanium`
   or `brushed` for the body. AirPods case: glossy white plastic. Pucks: white plastic.

---

## Step 21. Renders

1. Workspace switcher (top left) > **RENDER**.
2. **SETUP** > **Scene Settings**:
   - **Environment Library** tab: drag `Photo Booth` (or another soft studio) onto the canvas.
   - **Settings** tab: **Background**: Solid Color, dark charcoal (hex `17181B`).
     **Ground plane** on, **Flatten ground** on, **Reflections** off for a matte look.
   - **Camera**: Perspective, **Focal length** about 70 mm, **Exposure** adjust until white is not blown out.
3. Make the named views from the concept renders:
   - Orbit to match concept 01 (front-right, a little from above).
     Browser > **Named Views** > right-click > **New Named View** > `Hero`.
   - **FRONT** on the ViewCube > `Front StandBy`. **RIGHT** > `Side`.
     Back-right from slightly above > `Rear structure`.
4. For each named view: double-click it, then **RENDER** > **Render** (teapot):
   **Image size** 1920 x 1080, **Renderer** Local, **Quality** Final (or Excellent), **Render**.
5. In the **Rendering Gallery** at the bottom, open each image > **Save as** PNG.

Check: 4 PNGs that look like concept views 01, 02, 04 and 07.

---

## Step 22. Drawing

Before you start: in the design, hide the `Reference (not printed)` folder (eye icon).

1. **File** > **New Drawing** > **From Design**.
   - **Contents**: the `Dock` body (and `Steel plate` if you want it shown).
   - **Standard**: ISO. **Units**: mm. **Sheet size**: A3. **Create**.
2. Place the **Base View**: **Orientation** Front, **Scale** 1:2, **Style** Visible and Hidden Edges.
   Click to place it lower left. Then move up and click for the Top view, right for the Right view,
   up-right for an Iso view. Press Enter.
3. **CREATE** > **Section View**: click the Top view, draw the cut line along the centre (through
   the stem), place it. It shows the stem, the plate pocket and the exit slot.
4. **DIMENSIONS** > **Dimension**, add at least:
   - Front view: overall length **220**, base height **22**, pad centre height **126.8**.
   - Top view: depth **100**, post **Ø35.5**, cradle **69.6 x 30.7**, post-to-cradle spacing **110**.
   - Right view: angle **15°**, pad **Ø63.4**.
   - Section: plate pocket **12.5** deep, base skin **9.5**.
5. Title block: double-click it. Fill **Title** `3-in-1 Charging Dock`, your name, date,
   material `PLA + steel plate`, scale `1:2`.

Check: every view fits on the sheet, no dimension sits on top of another.

6. **OUTPUT** > **Export PDF**.

---

## Step 23. Export

1. Back in the design: **File** > **Export** > **Type**: Fusion Archive (`.f3d`). Save.
2. Right-click `Dock` > **Save As Mesh** > **Format** STL (binary), **Units** mm,
   **Refinement** High. Repeat for nothing else (the plate is bought steel, not printed).
3. Optional: **File** > **Export** > **STEP** for a neutral CAD copy.

Final checklist for marking:
- [ ] Every sketch fully constrained (browser sketch icons show no red, all lines black).
- [ ] 100 user parameters, each with a comment; 23 starred.
- [ ] No Configurations used, nothing inserted from other files.
- [ ] Renders (4 PNG), drawing (PDF), `.f3d` archive, STL.
