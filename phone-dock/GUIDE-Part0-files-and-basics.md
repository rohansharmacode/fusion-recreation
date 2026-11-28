# Part 0: Get the files into Fusion, and Fusion basics

Read this whole page once before Part 1. Part A puts the parameter script on your computer and in
Fusion. Part B explains each Fusion action the later steps use (how to type a dimension, how to
select a profile, and so on), so the steps can say "dimension it `base_t`" without repeating how.

Status: written without access to Fusion. Menu names match current Fusion (2025/2026). If a menu is
named slightly differently on your screen, tell me what you see.

---

## Part A. Get the script and put it where Fusion looks

You need exactly 2 files, in 1 folder:

```
PhoneStandParameters/
    PhoneStandParameters.py
    PhoneStandParameters.manifest
```

The folder name and the `.py` name must be exactly the same, including capital letters.

### A1. Download the files from GitHub

1. Open a web browser.
2. Go to `https://github.com/rohansharmacode/fusion-recreation`.
3. Sign in to GitHub if it asks (the repository may be private; you own it).
4. Near the top left of the file list there is a button that shows the branch name, usually `main`.
   Click it.
5. In the box that opens, type `wip/everything`.
6. Click `wip/everything` in the list. The page reloads on that branch.
7. Click the green **Code** button (top right of the file list).
8. Click **Download ZIP**. A file named something like `fusion-recreation-wip-everything.zip`
   goes to your Downloads folder.
9. Open your Downloads folder.
10. Windows: right-click the zip > **Extract All...** > **Extract**.
    Mac: double-click the zip.
11. Open the extracted folder, then open `phone-dock`.
12. You should see a folder named `PhoneStandParameters`. Open it and check it holds the 2 files above.

Windows only, recommended: in File Explorer click **View** > **Show** > **File name extensions**.
Then you can see the real names `PhoneStandParameters.py` and `PhoneStandParameters.manifest`
(not `.py.txt`).

### A2. Copy the folder into Fusion's Scripts folder

**Windows**
1. Press **Windows key + R**. The Run box opens.
2. Paste this and press Enter:
   `%APPDATA%\Autodesk\Autodesk Fusion 360\API\Scripts`
3. File Explorer opens the Scripts folder. (If Windows says it cannot find it, open Fusion once,
   then try again; Fusion makes the folder on first start.)
4. Is there already a folder named `PhoneStandParameters` (your old script)?
   - Yes: open it, delete the 2 old files inside, and copy the 2 new files in.
   - No: drag the whole `PhoneStandParameters` folder from step A1.12 into this window.
5. Open `Scripts\PhoneStandParameters` and check: exactly the 2 files, nothing else.

**Mac**
1. Open **Finder**.
2. Press **Shift + Cmd + G** (Go to Folder).
3. Paste and press Enter:
   `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Scripts`
4. Same as Windows step 4 and 5.

### A3. Make Fusion see the script

1. Start Fusion (or restart it if it was open while you copied).
2. At the top of the screen, click the **UTILITIES** tab.
3. In the **ADD-INS** panel, click **Scripts and Add-Ins**. (Shortcut: **Shift + S**.)
4. A dialog opens with a list. Type `Phone` in its search box.
5. You should see **PhoneStandParameters**. If you do, stop here: it is ready (you run it in Part 1, step 0.4).
6. If it is not listed:
   1. Click the **+** icon next to the search box.
   2. Click **Script or add-in from device**.
   3. Browse to the `PhoneStandParameters` folder (the one inside the Scripts folder from A2).
   4. Select the folder itself (do not open it) and click **Select Folder** (Mac: **Open**).
   5. It now appears in the list.
7. Close the dialog for now.

Do not run it yet. Part 1 first sets up a new design with the right preferences.

### A4. What NOT to import (coursework rules)

- Do not use **Insert > Insert Mesh**, **Insert > Insert into Current Design**, **Insert > McMaster-Carr**,
  or any downloaded phone, watch or AirPods model. "Never insert from other files."
- Do not use **Configurations**.
- Do not attach the concept renders as a canvas image. Keep them open in your browser instead:
  `https://claude.ai/artifact/2CDPSXx1eBZtTJz1Ku3Vqh`
- `PARAMETERS.md` (in `phone-dock`) lists every parameter and the value Fusion should show. Keep it
  open on a second screen or printed.

---

## Part B. Fusion basics used in every step

### B1. The screen
- **Toolbar** across the top. Tabs: **SOLID**, **SURFACE**, ... **UTILITIES**. Each tab has panels:
  **CREATE**, **MODIFY**, **ASSEMBLE**, **CONSTRUCT**, **INSPECT**, **INSERT**, **SELECT**.
- **Browser** on the left: the tree of everything (Origin, Bodies, Sketches, Construction).
- **ViewCube** top right: click a face (**FRONT**, **RIGHT**, **TOP**...) to look straight at it.
  The little house icon next to it is the Home view.
- **Timeline** along the bottom: one icon per feature, in order. Double-click an icon to edit it.
- Mouse: middle-button drag = pan. Shift + middle-button drag = orbit. Scroll = zoom.

### B2. Start a sketch
1. **SOLID** tab > **CREATE** panel > **Create Sketch** (first icon).
2. Orange planes (or the faces of your model) highlight. Click the plane or flat face asked for.
3. The view turns to face it and a **SKETCH** tab appears with its own **CREATE**, **MODIFY**,
   **CONSTRAINTS** panels and a green **FINISH SKETCH** button.
4. A **Sketch Palette** box appears on the right. Leave it open.

### B3. Draw
- Pick a tool (for example **CREATE** > **Line**), click a start point, click the next point.
  Press **Esc** to stop the tool.
- "Rough point (x, y)" in the guide means: click near that place. Exact values come from dimensions.
- While a tool is active, Fusion may show value boxes next to the mouse. You can ignore them;
  press **Esc** or just click. You add proper dimensions afterwards.
- To make a line a **construction** line (dashed, not part of a profile): click the line, press **X**.

### B4. Add a dimension with a parameter name
1. Press **D** (or **CREATE** > **Sketch Dimension**).
2. Click the thing to dimension:
   - one line = its length,
   - a circle = its diameter,
   - an arc = its radius,
   - two points (or a point and a line) = the distance between them.
3. Move the mouse away and click to place the dimension text. For two points, moving the mouse up/down
   gives a horizontal dimension; left/right gives a vertical one.
4. A box opens with the current number selected. Type the **expression** from the guide, for example
   `base_l - base_w`, and press **Enter**. Fusion moves the geometry to fit.
5. The dimension now shows the result (for example `120.00`). The guide's "Expected" value is what
   you should see. If you see something else, press **Ctrl+Z** and try again.
6. Distances are always positive. If a point jumps to the wrong side of the origin, press **Ctrl+Z**,
   drag the point back to the correct side, and dimension again.
7. Typed a wrong name? Fusion shows the box red. Check the spelling against `PARAMETERS.md`.

### B5. Add a constraint
1. In the **CONSTRAINTS** panel click the constraint icon (hover to see names: Coincident, Collinear,
   Concentric, Midpoint, Fix, Parallel, Perpendicular, Horizontal/Vertical, Tangent, Equal, Symmetry).
2. Click the first object, then the second. For **Symmetry**: line 1, line 2, then the symmetry line.
3. Press **Esc** when done.

### B6. Check a sketch is fully constrained
- All sketch lines turn **black** (blue means it can still move).
- Try to drag a point: it should not move.
- In the browser, a fully constrained sketch shows a small padlock on its icon (newer Fusion).
- The coursework needs every sketch fully constrained. Do not move on with blue lines.

### B7. Finish and rename a sketch
1. Click **FINISH SKETCH** (top right, green tick).
2. In the browser, open **Sketches**. Slowly double-click the new sketch name (or right-click >
   **Rename**). Type the name the guide gives. Press **Enter**.

### B8. Extrude
1. **SOLID** > **CREATE** > **Extrude** (shortcut **E**).
2. **Profiles**: click inside the closed shape(s). Shaded blue means selected. Shift-click to add more.
   Click again to unselect.
3. **Direction**: **One Side**, **Two Sides**, or **Symmetric**.
   With **Symmetric**, set **Measurement** to **Whole Length** when the guide says so.
4. **Extent Type**: **Distance** (type a value) or **All** (through everything).
5. **Distance**: click the box, delete the number, type the expression (for example `base_t`), press **Tab**.
   A negative value, or the flip arrow next to the box, reverses the direction.
6. **Operation**: **Join** (add to the body), **Cut** (remove), **New Body**.
7. Look at the preview, then click **OK**.

### B9. Fillet and chamfer
1. **SOLID** > **MODIFY** > **Fillet** (shortcut **F**) or **Chamfer**.
2. Click the edges. Selected edges turn blue.
3. Type the radius or distance expression in the box. Click **OK**.

### B10. Measure (for the Check lines)
1. **INSPECT** > **Measure** (shortcut **I**).
2. Click the first object (a face, edge or point), then the second.
3. Read **Distance** (or **Area**) in the dialog. Set **Precision** to 0.000 at the top of the dialog
   to compare with the guide.
4. Click **Close** (or press Esc). Click the **Restart** icon in the dialog to measure something new.

### B11. Save a version
1. Press **Ctrl+S** (Mac **Cmd+S**).
2. Type the comment the guide gives in **Version Description**. Click **OK**.
   If something goes wrong later, you can open an older version from the Data Panel.

### B12. Show and hide
- The eye icon next to anything in the browser shows or hides it. Sketches you finished are often
  hidden automatically after an extrude; click the eye to see them again.
