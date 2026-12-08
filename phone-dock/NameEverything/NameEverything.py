"""NameEverything: gives the dock's sketches, features, planes and bodies clear names.

Each sketch is recognised by the parameter names its dimensions use, so the order of the
timeline does not matter. Features and bodies are named after the sketch they come from.
Nothing is moved or resized; only names change (Ctrl+Z undoes it).
Run: UTILITIES > Scripts and Add-Ins > NameEverything > Run arrow.
"""
import re
import traceback
import adsk.core
import adsk.fusion

# (sketch name, parameter names that must ALL appear in the sketch's dimensions), most specific first
SKETCH_RULES = [
    ("Phone outline", ["phone_h", "phone_w"]),
    ("Camera bump", ["cam_h", "cam_w"]),
    ("Base outline", ["base_l", "base_w"]),
    ("Stem taper", ["stem_base", "stem_top"]),
    ("Stem profile", ["stem_len"]),
    ("Hub and pad", ["hub_d"]),
    ("Puck pocket", ["pad_pocket"]),
    ("MagSafe hole", ["pad_hole_r"]),
    ("Watch pocket", ["post_pocket"]),
    ("Chin rest", ["chin_w"]),
    ("Watch hole", ["watch_hole_z"]),
    ("Watch groove", ["groove_w + 1"]),
    ("Stem groove", ["groove_w"]),
    ("AirPods well", ["well_l"]),
    ("Cradle", ["cradle_l"]),
    ("Plug shaft", ["usb_w", "usb_t", "pods_x"]),
    ("Watch post", ["post_d"]),
    ("Feet", ["foot_d"]),
    ("MagSafe puck", ["mag_d"]),
    ("Watch puck", ["watch_d"]),
    ("AirPods case", ["pods_w", "pods_t"]),
    ("Watch", ["watch_w"]),
]
BODY_NAMES = {"Phone outline": "iPhone 16 Pro", "Camera bump": "Camera bump", "MagSafe puck": "MagSafe puck",
              "Watch puck": "Watch puck", "AirPods case": "AirPods Pro 2", "Watch": "Watch", "Base outline": "Dock"}
FILLET_NAMES = {"stem_r": "Stem edge round", "stem_blend": "Stem blend into base", "r_soft": "Soft edge round",
                "r_small": "Small edge round", "3 * r_small": "Post top round", "2 * wall": "Corner round",
                "phone_edge": "Phone edge round", "r_soft + r_small": "AirPods top round", "r_small / 4": "Edge break"}
PLANE_NAMES = {"post_face": "Watch face", "-post_face": "Watch face", "watch_x": "Watch section", "pods_x": "Watch section"}


def exprs_of_sketch(sk):
    out = []
    for i in range(sk.sketchDimensions.count):
        try:
            out.append(sk.sketchDimensions.item(i).parameter.expression)
        except Exception:
            pass
    return out


def uses(exprs, name):
    pat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])")
    if " " in name:
        return any(name.replace(" ", "") in e.replace(" ", "") for e in exprs)
    return any(pat.search(e) for e in exprs)


def unique(name, used):
    if name not in used:
        used[name] = 1
        return name
    used[name] += 1
    return "%s %d" % (name, used[name])


def sketch_of(feature):
    try:
        prof = feature.profile
        if isinstance(prof, adsk.core.ObjectCollection) or hasattr(prof, "count"):
            prof = prof.item(0)
        return prof.parentSketch
    except Exception:
        return None


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        root = design.rootComponent
        log, unknown, used = [], [], {}

        # 1. sketches
        sk_name = {}
        for i in range(root.sketches.count):
            sk = root.sketches.item(i)
            ex = exprs_of_sketch(sk)
            new = None
            for name, needs in SKETCH_RULES:
                if all(uses(ex, n) for n in needs):
                    new = name
                    break
            if new:
                new = unique(new, used)
                sk.name = new
                sk_name[sk.entityToken] = new
                log.append(new)
            else:
                unknown.append(sk.name)

        # 2. extrudes (and the bodies they create)
        NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        CUT = adsk.fusion.FeatureOperations.CutFeatureOperation
        for i in range(root.features.extrudeFeatures.count):
            f = root.features.extrudeFeatures.item(i)
            sk = sketch_of(f)
            base = sk_name.get(sk.entityToken) if sk else None
            if not base:
                continue
            verb = "cut" if f.operation == CUT else ("body" if f.operation == NEW else "extrude")
            f.name = unique("%s %s" % (base, verb), used)
            if f.operation == NEW and base in BODY_NAMES:
                for j in range(f.bodies.count):
                    f.bodies.item(j).name = BODY_NAMES[base]

        # 3. fillets and chamfers
        for i in range(root.features.filletFeatures.count):
            f = root.features.filletFeatures.item(i)
            try:
                e = f.edgeSets.item(0).radius.expression
            except Exception:
                e = ""
            key = e.replace(" mm", "").strip()
            f.name = unique(FILLET_NAMES.get(key, "Fillet " + key if key else "Fillet"), used)
        for i in range(root.features.chamferFeatures.count):
            root.features.chamferFeatures.item(i).name = unique("Base bottom chamfer", used)

        # 4. construction planes
        for i in range(root.constructionPlanes.count):
            pl = root.constructionPlanes.item(i)
            try:
                e = pl.definition.offset.expression.replace(" mm", "").strip()
                if e in PLANE_NAMES:
                    pl.name = unique(PLANE_NAMES[e], used)
            except Exception:
                pass

        # 5. the main body: largest volume
        best, vol = None, -1
        for i in range(root.bRepBodies.count):
            b = root.bRepBodies.item(i)
            if b.volume > vol:
                best, vol = b, b.volume
        if best:
            best.name = "Dock"

        msg = "Named %d sketches, plus their features and bodies." % len(log)
        if unknown:
            msg += "\n\nNot recognised (name these by hand, or delete if unused):\n" + ", ".join(unknown)
        ui.messageBox(msg, "NameEverything")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))
