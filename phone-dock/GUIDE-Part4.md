# Part 4: Plate, stand-ins, materials, renders, drawing, export (steps 18 to 23)

Coursework rule: no phone, watch or AirPods models from other files. Step 19 builds simple stand-ins
from the same parameters, only for the renders.

Status: not yet run in Fusion. Material and appearance names change between Fusion versions,
so the steps give search words. If nothing matches, tell me what the list shows.

---

## Step 18. Steel plate body

1. Click **BOTTOM** on the ViewCube.
2. **Create Sketch** > click the **floor of the plate pocket** (the flat face 12.5 deep inside the pocket).
3. **Center Rectangle** inside the pocket, about 70 x 34. **Esc**.
4. **Project / Include** > **Project** > click the 4 edges of the pocket floor > **OK**.
5. **D**: rectangle X edge `plate_l` (**70.00**), Y edge `plate_w` (**34.00**).
6. **D**: rectangle's left edge to the projected pocket left edge: `clearance` (0.50).
7. **D**: rectangle's front edge to the projected pocket front edge: `clearance` (0.50).
8. Check: black.
9. **FINISH SKETCH**. Rename `Plate`.
10. **E** > click the inner rectangle only.
11. **Distance**: `plate_t` (**12.00**), going **down** toward the table (out of the pocket).
12. **Operation**: **New Body**. **OK**.
13. Browser > **Bodies** > rename the new body `Steel plate`.

Check: **I** > plate bottom face > base bottom face: **0.500** (the plate sits 0.5 inside the pocket).

---

## Step 19. Stand-in bodies for the renders

### 19.1 Make a folder for them
1. Browser > right-click **Bodies** > **New Folder**.
2. Name it `Reference (not printed)`.

### 19.2 Phone
1. **Create Sketch** > click the **front face of the pad** (the flat ring around the pocket).
2. **Project / Include** > **Project** > click the pad's outer circle edge > **OK**.
3. **Center Rectangle**: click the **centre of the projected circle** (it snaps) > drag to a landscape
   rectangle about 150 x 71 > click > **Esc**.
4. **D**: long edge `phone_h` (**149.61**), short edge `phone_w` (**71.45**).
5. Keep the long edge level: **Project / Include** > **Project** > in the browser click **Origin** > **X**
   (the X axis) > **OK**. Then **Parallel**: the rectangle's long edge, then the projected X axis line.
6. **MODIFY** > **Fillet** (sketch fillet) > click each of the 4 corners > type `phone_corner_r` (12.80) > Enter.
7. **FINISH SKETCH**. Rename `Phone outline`.
8. **E** > the rounded rectangle > **Distance** `phone_t` (**8.25**) forward > **New Body** > **OK**.
9. Rename the body `iPhone 16 Pro (ref)`. Drag it into the `Reference (not printed)` folder.
10. **F** > click its front edge loop and back edge loop > **Radius** `phone_edge_r` (2.30) > **OK**.

### 19.3 MagSafe puck
1. **Create Sketch** > the puck pocket floor.
2. **Center Diameter Circle**, **Concentric** with the pocket edge, **D** `puck_d` (**55.40**).
3. **FINISH SKETCH**. Rename `MagSafe puck`.
4. **E** > the circle > `puck_t` (**4.50**) forward > **New Body**. Rename `MagSafe puck (ref)`. Into the folder.

Note: the phone body sits on the pad face and the puck body fills the pocket. They touch, which is correct.

### 19.4 Watch puck
1. **Create Sketch** > the watch pocket floor.
2. **Center Diameter Circle**, **Concentric** with the pocket edge, **D** `watch_d` (**27.50**).
3. **FINISH SKETCH**. Rename `Watch puck`.
4. **E** > `watch_t` (**7.00**) forward > **New Body**. Rename `Watch puck (ref)`. Into the folder.

### 19.5 AirPods case
1. **Create Sketch** > the AirPods well floor.
2. **Center Rectangle** on the well centre; **D** `pods_w` (**60.60**) and `pods_t` (**21.70**);
   centre dimensions `pods_x` and `-front_y` from the origin.
3. **FINISH SKETCH**. Rename `AirPods case`.
4. **E** > the rectangle (not the plug shaft) > `pods_h` (**45.20**) up > **New Body**.
   Rename `AirPods Pro 2 (ref)`. Into the folder.
5. **F** > its 4 vertical edges > `2 * wall` (8.00) > **OK**.
6. **F** > its top edge loop > `5` > **OK**. (Looks only; it is a stand-in.)

Check: **FRONT** view with everything showing looks like concept view 02:
phone bottom 14.5 above the post top and 17.0 above the AirPods case.

---

## Step 20. Materials

### 20.1 Physical material (sets the mass)
1. Browser: right-click `Dock` > **Physical Material**.
2. In the search box type `PLA`. If nothing, type `ABS`.
3. Drag the result onto `Dock` in the view. Close.
4. Right-click `Steel plate` > **Physical Material** > search `Steel` > drag onto the plate > close.
5. Right-click `Steel plate` > **Properties**.

Check: **Volume** 28,560 mm^3, **Mass** about 224 g.

### 20.2 Appearance (sets the look in renders)
1. **SOLID** > **MODIFY** > **Appearance** (or press **A**).
2. At the top, **Apply To**: **Bodies/Components**.
3. Search `matte`. Pick a matte off-white or warm grey plastic. Drag it onto `Dock`.
4. Change **Apply To** to **Faces**.
5. Search `anodized`. Pick a grey anodized aluminium. Drag it onto each face of the stem, the hub,
   and the pad rim and back (one face at a time). Leave the base, post and cradle matte.
6. **Apply To**: **Bodies/Components**. `Steel plate`: search `steel` (satin or brushed).
7. Phone body: search `titanium` or `brushed`; then **Faces**, search `glass` (dark) for the front face.
8. AirPods case: search `plastic glossy white`. Both pucks: `plastic white`.
9. Close the Appearance dialog.

---

## Step 21. Renders

### 21.1 Set up the scene
1. Top left, click the workspace name (**DESIGN**) > choose **RENDER**.
2. **SETUP** > **Scene Settings**.
3. **Environment Library** tab: drag **Photo Booth** (or another soft studio) onto the model.
4. **Settings** tab:
   - **Background**: Solid Color. Click the colour and enter hex `17181B` (dark charcoal).
   - **Ground plane**: on. **Flatten ground**: on. **Reflections**: off.
   - **Camera**: Perspective. **Focal length**: about 70 mm.
   - **Exposure**: lower it if the white base looks blown out.
5. Close Scene Settings.

### 21.2 Save the camera views
1. Orbit (Shift + middle-drag) to a front-right view from slightly above, like concept 01.
2. Browser > right-click **Named Views** > **New Named View**. Rename it `Hero`.
3. ViewCube **FRONT** > new named view `Front StandBy`.
4. ViewCube **RIGHT** > new named view `Side`.
5. Orbit to back-right, slightly above, like concept 07 > new named view `Rear structure`.

### 21.3 Render each view
1. Browser > double-click the named view `Hero`.
2. **RENDER** panel > **Render** (teapot icon).
3. **Image Size**: 1920 x 1080. **Renderer**: Local Renderer. **Quality**: Final (or Excellent).
4. Click **Render**. Wait (minutes, depending on your PC).
5. The image appears in the **Rendering Gallery** at the bottom. Click it to open.
6. **Save As** > PNG > name `dock-hero.png`.
7. Repeat 1 to 6 for `Front StandBy`, `Side`, `Rear structure`.

Check: 4 PNG files that look like concept views 01, 02, 04 and 07.

---

## Step 22. Drawing

### 22.1 Prepare
1. Workspace back to **DESIGN**.
2. Browser: click the eye on the `Reference (not printed)` folder to hide the stand-ins.
3. **Ctrl+S**, `Before drawing`.

### 22.2 Create the drawing
1. **File** > **New Drawing** > **From Design**.
2. **Contents**: select `Dock` (and `Steel plate` if you want it shown).
3. **Standard**: ISO. **Units**: mm. **Sheet size**: A3.
4. Click **OK**. A drawing tab opens with a base view following your mouse.

### 22.3 Views
1. In the **Drawing View** dialog: **Orientation**: Front. **Style**: Visible and Hidden Edges. **Scale**: 1:2.
2. Click on the sheet, lower left, to place the front view. Click **OK**.
3. **CREATE** > **Projected View** > click the front view > move up > click (top view) > move right > click
   (right view) > move up-right > click (iso view) > press **Enter**.
4. **CREATE** > **Section View** > click the top view.
5. Click a point just in front of the base on its centre line, then a point just behind the base on
   the centre line (the cut runs front to back through the stem). Press **Enter**.
6. Move the mouse to place the section beside the views, click, then **OK**.

### 22.4 Dimensions
**DIMENSIONS** > **Dimension**, then click edges and place:
1. Front view: overall length **220**, base height **22**, pad centre height **126.8** (base bottom to pad centre mark).
2. Top view: depth **100**, post **Ø35.5**, cradle **69.6** and **30.7**, post to cradle centres **110**.
3. Right view: angle **15°** (stem front edge to vertical), pad **Ø63.4**.
4. Section: plate pocket depth **12.5**, skin above it **9.5**, exit **5.6** high.
5. Move any overlapping dimension so none sit on top of each other.

### 22.5 Title block
1. Double-click the title block (bottom right).
2. Fill: **Title** `3-in-1 Charging Dock`, your name, the date, material `PLA + steel plate`, scale `1:2`.
3. Click outside to finish.

### 22.6 PDF
1. **OUTPUT** > **Export PDF**.
2. Save as `3-in-1-dock-drawing.pdf`.

---

## Step 23. Export

1. Go back to the design tab.
2. **File** > **Export**. **Type**: **Fusion Archive Files (*.f3d)**. Choose a folder. **Export**.
3. Browser: right-click `Dock` > **Save As Mesh**. **Format**: STL (Binary). **Unit Type**: Millimeter.
   **Refinement**: High. **OK** > save as `dock.stl`.
4. Optional: **File** > **Export** > **STEP Files (*.stp)** for a neutral copy.

## Final checklist for marking
- [ ] Every sketch fully constrained (all black; padlock icons in the browser).
- [ ] 100 user parameters, each with a comment; 23 starred.
- [ ] No Configurations used. Nothing inserted from other files.
- [ ] 4 render PNGs, the drawing PDF, the `.f3d` archive, the STL.
