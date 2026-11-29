# Floating-pad dock: user parameters

105 parameters, 24 starred. Generated from `params_model.py` (run `python3 build_table.py`).
Driving = typed number. Derived = expression; the Value column is what Fusion should show.

| # | Name | Expression | Value | Unit | Star | Comment |
|---|---|---|---|---|---|---|
| 1 | `phone_h` | `149.61` | 149.61 | mm | yes | iPhone 16 Pro height (Apple drawing) |
| 2 | `phone_w` | `71.45` | 71.45 | mm | yes | iPhone 16 Pro width (Apple drawing) |
| 3 | `phone_t` | `8.25` | 8.25 | mm | yes | iPhone 16 Pro thickness (Apple drawing) |
| 4 | `phone_corner_r` | `12.8` | 12.8 | mm |  | Phone plan corner radius (Apple drawing) |
| 5 | `phone_edge_r` | `2.3` | 2.3 | mm |  | Phone side edge radius (Apple drawing) |
| 6 | `bezel` | `2.44` | 2.44 | mm |  | Screen black border (Apple drawing) |
| 7 | `cam_w` | `38.2` | 38.2 | mm |  | Camera plateau width (Apple drawing) |
| 8 | `cam_h` | `36.9` | 36.9 | mm |  | Camera plateau height (Apple drawing) |
| 9 | `cam_t` | `2.05` | 2.05 | mm |  | Camera plateau proud of back (Apple drawing) |
| 10 | `cam_inset` | `4.7` | 4.7 | mm |  | Plateau inset from top and side edge (Apple drawing) |
| 11 | `lens_d` | `16.2` | 16.2 | mm |  | Lens ring diameter (Apple drawing) |
| 12 | `flash_d` | `6.92` | 6.92 | mm |  | Flash window diameter (Apple drawing) |
| 13 | `magsafe_y` | `phone_h / 2` | 74.805 | mm |  | MagSafe ring centre from phone top edge |
| 14 | `puck_d` | `55.4` | 55.4 | mm | yes | MagSafe charger diameter (ChargerLab teardown) |
| 15 | `puck_t` | `4.5` | 4.5 | mm | yes | MagSafe charger thickness (ChargerLab teardown) |
| 16 | `watch_d` | `27.5` | 27.5 | mm | yes | Apple Watch charger puck diameter |
| 17 | `watch_t` | `7` | 7 | mm | yes | Apple Watch charger puck thickness |
| 18 | `watch_case_w` | `39` | 39 | mm |  | Apple Watch Series 10 46 mm case width (Apple tech specs) |
| 19 | `pods_w` | `60.6` | 60.6 | mm | yes | AirPods Pro 2 USB-C case width (Apple tech specs) |
| 20 | `pods_t` | `21.7` | 21.7 | mm | yes | AirPods Pro 2 USB-C case depth (Apple tech specs) |
| 21 | `pods_h` | `45.2` | 45.2 | mm | yes | AirPods Pro 2 USB-C case height (Apple tech specs) |
| 22 | `plug_tip` | `6.65` | 6.65 | mm |  | USB-C plug metal tip length (USB-IF spec) |
| 23 | `plug_w` | `12.35` | 12.35 | mm |  | USB-C plug overmould width (USB-IF spec max) |
| 24 | `plug_t` | `6.5` | 6.5 | mm |  | USB-C plug overmould thickness (USB-IF spec max) |
| 25 | `plug_l` | `plug_tip + 14` | 20.65 | mm |  | Whole plug length: tip + 14 mm overmould |
| 26 | `cable_d` | `4.6` | 4.6 | mm |  | Charger cable diameter |
| 27 | `clearance` | `0.5` | 0.5 | mm | yes | Loose gap per side (phone, AirPods, plate) |
| 28 | `fit` | `0.15` | 0.15 | mm | yes | Press-fit gap per side (pucks, plug) |
| 29 | `wall` | `4` | 4 | mm | yes | Minimum wall thickness |
| 30 | `fillet_r` | `2` | 2 | mm |  | Small edge fillet (pad rims, chin rest) |
| 31 | `soft_r` | `3` | 3 | mm | yes | Soft outer edge round and blend into base (post, cradle, base, hub) |
| 32 | `tower_blend_r` | `8` | 8 | mm |  | Blend where the watch post and AirPods cradle rise out of the base |
| 33 | `base_edge_r` | `10` | 10 | mm |  | Big round on the base top edge |
| 34 | `foot_d` | `10` | 10 | mm |  | Rubber foot diameter |
| 35 | `foot_t` | `3` | 3 | mm |  | Rubber foot thickness |
| 36 | `foot_gap` | `1` | 1 | mm |  | How far feet stand proud of the base |
| 37 | `cable_w` | `cable_d + 2 * clearance` | 5.6 | mm |  | Cable channel width and depth |
| 38 | `cable_g` | `cable_d + clearance` | 5.1 | mm |  | Open groove width in pad, stem and post |
| 39 | `bend_r` | `3 * cable_d` | 13.8 | mm |  | Minimum cable bend radius |
| 40 | `base_l` | `220` | 220 | mm | yes | Base length (X) |
| 41 | `base_w` | `100` | 100 | mm | yes | Base depth (Y) |
| 42 | `base_t` | `30` | 30 | mm | yes | Base height (thick slab: AirPods sit in a low tray, neck grows out of it) |
| 43 | `base_r` | `base_w / 2` | 50 | mm |  | End radius: full round gives the pill shape |
| 44 | `base_chamfer` | `3` | 3 | mm |  | Bottom chamfer: shadow line so the base floats |
| 45 | `plate_l` | `70` | 70 | mm |  | Steel weight plate length |
| 46 | `plate_w` | `34` | 34 | mm |  | Steel weight plate width |
| 47 | `plate_t` | `12` | 12 | mm | yes | Steel weight plate thickness (about 224 g) |
| 48 | `plate_y` | `-25` | -25 | mm |  | Plate centre Y (front half, clear of cables) |
| 49 | `plate_skin` | `base_t - plate_t - clearance` | 17.5 | mm |  | Base material above plate pocket |
| 50 | `pad_tilt` | `15` | 15 | deg | yes | Pad lean back from vertical |
| 51 | `float_gap` | `30` | 30 | mm | yes | Extra lift so the portrait phone floats |
| 52 | `stem_w` | `26` | 26 | mm |  | Stem width at the pad (X) |
| 53 | `stem_w_foot` | `40` | 40 | mm |  | Stem width at the base (taper for strength) |
| 54 | `stem_t` | `16` | 16 | mm |  | Stem thickness (behind the pad back plane) |
| 55 | `stem_r` | `stem_t / 3` | 5.333 | mm |  | Round on the 4 long stem edges |
| 56 | `foot_blend_r` | `12` | 12 | mm |  | Fillet where the stem flows into the base |
| 57 | `web_r` | `60` | 60 | mm | yes | Radius of the sweeping web from base to stem front |
| 58 | `web_w` | `22` | 22 | mm |  | Web width (narrower than the stem so it clears the AirPods cradle) |
| 59 | `stem_y` | `10` | 10 | mm |  | Y of stem front face at base top (pad back plane starts here) |
| 60 | `pad_skin` | `3` | 3 | mm |  | Pad material behind the puck |
| 61 | `pad_d` | `puck_d + 2 * wall` | 63.4 | mm |  | Pad diameter |
| 62 | `pad_t` | `puck_t + pad_skin` | 7.5 | mm |  | Pad thickness |
| 63 | `hub_d` | `pad_d - 2 * wall` | 55.4 | mm |  | Collar disc behind the pad that the stem grows from |
| 64 | `hub_back_r` | `6` | 6 | mm |  | Big round on the collar back edge (makes it a soft cone) |
| 65 | `hub_t` | `stem_t` | 16 | mm |  | Hub depth behind the pad (flush with stem back) |
| 66 | `puck_pocket_d` | `puck_d + 2 * fit` | 55.7 | mm |  | Pocket for MagSafe puck (press fit) |
| 67 | `pad_z` | `phone_h / 2 + base_t + float_gap` | 134.805 | mm |  | Pad centre height above table |
| 68 | `pad_y` | `stem_y + (pad_z - base_t) * tan(pad_tilt)` | 38.082 | mm |  | Pad back-face centre Y |
| 69 | `stem_len` | `(pad_z - base_t) / cos(pad_tilt)` | 108.502 | mm |  | Stem front edge length, base top to pad centre |
| 70 | `pods_x` | `55` | 55 | mm | yes | AirPods cradle centre X (right) |
| 71 | `watch_x` | `-pods_x` | -55 | mm |  | Watch post centre X (left, mirrors cradle) |
| 72 | `front_y` | `-15` | -15 | mm |  | Y of watch post and AirPods cradle centres |
| 73 | `watch_z` | `60` | 60 | mm | yes | Watch puck centre height above table |
| 74 | `post_d` | `watch_d + 2 * wall` | 35.5 | mm |  | Watch post diameter |
| 75 | `post_h` | `watch_z + watch_d / 2 + wall` | 77.75 | mm |  | Watch post top height above table |
| 76 | `watch_pocket_d` | `watch_d + 2 * fit` | 27.8 | mm |  | Pocket for watch puck (press fit) |
| 77 | `chin_z` | `watch_z - watch_case_w / 2` | 40.5 | mm |  | Chin rest top: watch case sits here |
| 78 | `chin_d` | `8` | 8 | mm |  | Chin rest reach out of the post front |
| 79 | `chin_t` | `wall` | 4 | mm |  | Chin rest lip thickness (earlier fix: not thinner than wall) |
| 80 | `chin_w` | `22` | 22 | mm |  | Chin rest width (X) |
| 81 | `watch_face_y` | `front_y - post_d / 2 + 1.5` | -31.25 | mm |  | Y of the watch puck face (plane for pocket and chin) |
| 82 | `pods_well_d` | `15` | 15 | mm | yes | Depth the AirPods case sits in the cradle |
| 83 | `pods_floor_z` | `plug_l - plug_tip + bend_r + cable_d / 2` | 30.1 | mm |  | Cradle floor height (earlier fix: room for plug + bend) |
| 84 | `pods_top_z` | `pods_floor_z + pods_well_d` | 45.1 | mm |  | Cradle top height above table |
| 85 | `well_l` | `pods_w + 2 * clearance` | 61.6 | mm |  | AirPods well length |
| 86 | `well_t` | `pods_t + 2 * clearance` | 22.7 | mm |  | AirPods well depth (Y) |
| 87 | `cradle_l` | `well_l + 2 * wall` | 69.6 | mm |  | Cradle outer length |
| 88 | `cradle_t` | `well_t + 2 * wall` | 30.7 | mm |  | Cradle outer depth (Y) |
| 89 | `plug_hole_w` | `plug_w + 2 * fit` | 12.65 | mm |  | Plug shaft width |
| 90 | `plug_hole_t` | `plug_t + 2 * fit` | 6.8 | mm |  | Plug shaft thickness |
| 91 | `chan_y` | `25` | 25 | mm |  | Y of the rear cable channel under the base |
| 92 | `w_hole_z` | `watch_z - watch_pocket_d / 2 + plug_hole_t / 2` | 49.5 | mm |  | Watch cable hole centre height (at pocket bottom rim) |
| 93 | `mag_hole_r` | `puck_pocket_d / 2 - plug_hole_t / 2` | 24.45 | mm |  | MagSafe cable hole centre below pad centre (at pocket rim) |
| 94 | `w_hole_y` | `front_y + post_d / 2 + plug_hole_w / 2` | 9.075 | mm |  | Watch cable drop hole centre Y (just behind post) |
| 95 | `s_hole_y` | `stem_y + stem_t / cos(pad_tilt) + soft_r + plug_hole_w / 2` | 35.889 | mm |  | MagSafe cable drop hole centre Y (just behind the stem, in its curved foot) |
| 96 | `relief_h` | `pods_floor_z - (plug_l - plug_tip)` | 16.1 | mm |  | Height of cable bend pocket under the AirPods plug |
| 97 | `exit_w` | `3 * cable_d + 4 * clearance` | 15.8 | mm |  | Back exit width (3 cables side by side) |
| 98 | `exit_h` | `cable_w` | 5.6 | mm |  | Back exit height |
| 99 | `foot_x` | `base_l / 2 - 30` | 80 | mm |  | Foot centre X (both sides) |
| 100 | `foot_y` | `base_w / 2 - 20` | 30 | mm |  | Foot centre Y (front and back) |
| 101 | `foot_pocket` | `foot_t - foot_gap` | 2 | mm |  | Foot pocket depth |
| 102 | `cam_gap` | `magsafe_y - pad_d / 2 - cam_inset - cam_h` | 1.505 | mm |  | CHECK > 0: camera plateau clears pad |
| 103 | `portrait_gap` | `pad_z - phone_h / 2 * cos(pad_tilt) - base_t` | 32.549 | mm |  | CHECK > 0: portrait phone above base |
| 104 | `land_gap` | `pad_z - phone_w / 2 * cos(pad_tilt) - post_h` | 22.547 | mm |  | CHECK > 0: landscape phone above watch post |
| 105 | `land_gap_pods` | `pad_z - phone_w / 2 * cos(pad_tilt) - pods_floor_z - pods_h` | 24.997 | mm |  | CHECK > 0: landscape phone above AirPods |

## Removed from the wedge design

| Old | Replaced by |
|---|---|
| `view_angle` | pad_tilt (lean from vertical, not view angle) |
| `lip_h` | none (no ledge: MagSafe holds the phone) |
| `ledge_z` | pad_z |
| `rest_margin` | none |
| `bay_w` | cradle_l |
| `slot_w` | none (no phone slot) |
| `case_t` | none |

## Checks

These four must stay above 0. The script warns if one is not.

- `cam_gap` = 1.505 mm
- `portrait_gap` = 32.549 mm
- `land_gap` = 22.547 mm
- `land_gap_pods` = 24.997 mm
