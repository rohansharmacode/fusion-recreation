# Floating-pad dock: user parameters

95 parameters, 23 starred. Generated from `params_model.py` (run `python3 build_table.py`).
Driving = typed number. Derived = expression; the Value column is what Fusion should show.

| # | Name | Expression | Value | Unit | Star | Comment |
|---|---|---|---|---|---|---|
| 1 | `phone_h` | `149.61` | 149.61 | mm | yes | iPhone 16 Pro height (Apple drawing) |
| 2 | `phone_w` | `71.45` | 71.45 | mm | yes | iPhone 16 Pro width (Apple drawing) |
| 3 | `phone_t` | `8.25` | 8.25 | mm | yes | iPhone 16 Pro thickness (Apple drawing) |
| 4 | `phone_r` | `12.8` | 12.8 | mm |  | Phone plan corner radius (Apple drawing) |
| 5 | `phone_edge` | `2.3` | 2.3 | mm |  | Phone side edge radius (Apple drawing) |
| 6 | `bezel` | `2.44` | 2.44 | mm |  | Screen black border (Apple drawing) |
| 7 | `cam_w` | `38.2` | 38.2 | mm |  | Camera plateau width (Apple drawing) |
| 8 | `cam_h` | `36.9` | 36.9 | mm |  | Camera plateau height (Apple drawing) |
| 9 | `cam_t` | `2.05` | 2.05 | mm |  | Camera plateau proud of back (Apple drawing) |
| 10 | `cam_in` | `4.7` | 4.7 | mm |  | Plateau inset from top and side edge (Apple drawing) |
| 11 | `lens_d` | `16.2` | 16.2 | mm |  | Lens ring diameter (Apple drawing) |
| 12 | `flash_d` | `6.92` | 6.92 | mm |  | Flash window diameter (Apple drawing) |
| 13 | `mag_y` | `phone_h / 2` | 74.805 | mm |  | MagSafe ring centre from phone top edge |
| 14 | `mag_d` | `55.4` | 55.4 | mm | yes | MagSafe charger diameter (ChargerLab teardown) |
| 15 | `mag_t` | `4.5` | 4.5 | mm | yes | MagSafe charger thickness (ChargerLab teardown) |
| 16 | `watch_d` | `27.5` | 27.5 | mm | yes | Apple Watch charger puck diameter |
| 17 | `watch_t` | `7` | 7 | mm | yes | Apple Watch charger puck thickness |
| 18 | `watch_w` | `39` | 39 | mm |  | Apple Watch Series 10 46 mm case width (Apple tech specs) |
| 19 | `pods_w` | `60.6` | 60.6 | mm | yes | AirPods Pro 2 USB-C case width (Apple tech specs) |
| 20 | `pods_t` | `21.7` | 21.7 | mm | yes | AirPods Pro 2 USB-C case depth (Apple tech specs) |
| 21 | `pods_h` | `45.2` | 45.2 | mm | yes | AirPods Pro 2 USB-C case height (Apple tech specs) |
| 22 | `plug_tip` | `6.65` | 6.65 | mm |  | USB-C plug metal tip length (USB-IF spec) |
| 23 | `plug_w` | `12.35` | 12.35 | mm |  | USB-C plug overmould width (USB-IF spec max) |
| 24 | `plug_t` | `6.5` | 6.5 | mm |  | USB-C plug overmould thickness (USB-IF spec max) |
| 25 | `plug_l` | `plug_tip + 14` | 20.65 | mm |  | Whole plug length: tip + 14 mm overmould |
| 26 | `cable_d` | `4.6` | 4.6 | mm |  | Charger cable diameter |
| 27 | `gap` | `0.5` | 0.5 | mm | yes | Loose gap per side (phone, AirPods, plate) |
| 28 | `fit` | `0.15` | 0.15 | mm | yes | Press-fit gap per side (pucks, plug) |
| 29 | `wall` | `4` | 4 | mm | yes | Minimum wall thickness |
| 30 | `r_small` | `2` | 2 | mm |  | Small edge fillet (pad rims, chin rest) |
| 31 | `r_soft` | `3` | 3 | mm | yes | Soft outer edge round and blend into base (post, cradle, base, hub) |
| 32 | `foot_d` | `10` | 10 | mm |  | Rubber foot diameter |
| 33 | `foot_t` | `3` | 3 | mm |  | Rubber foot thickness |
| 34 | `foot_up` | `1` | 1 | mm |  | How far feet stand proud of the base |
| 35 | `chan_w` | `cable_d + 2 * gap` | 5.6 | mm |  | Cable channel width and depth |
| 36 | `groove_w` | `cable_d + gap` | 5.1 | mm |  | Open groove width in pad, stem and post |
| 37 | `bend_r` | `3 * cable_d` | 13.8 | mm |  | Minimum cable bend radius |
| 38 | `base_l` | `220` | 220 | mm | yes | Base length (X) |
| 39 | `base_w` | `100` | 100 | mm | yes | Base depth (Y) |
| 40 | `base_h` | `22` | 22 | mm | yes | Base height |
| 41 | `base_r` | `base_w / 2` | 50 | mm |  | End radius: full round gives the pill shape |
| 42 | `base_cham` | `3` | 3 | mm |  | Bottom chamfer: shadow line so the base floats |
| 43 | `plate_l` | `70` | 70 | mm |  | Steel weight plate length |
| 44 | `plate_w` | `34` | 34 | mm |  | Steel weight plate width |
| 45 | `plate_t` | `12` | 12 | mm | yes | Steel weight plate thickness (about 224 g) |
| 46 | `plate_y` | `-25` | -25 | mm |  | Plate centre Y (front half, clear of cables) |
| 47 | `plate_top` | `base_h - plate_t - gap` | 9.5 | mm |  | Base material above plate pocket |
| 48 | `tilt` | `15` | 15 | deg | yes | Pad lean back from vertical |
| 49 | `lift` | `30` | 30 | mm | yes | Extra lift so the portrait phone floats |
| 50 | `stem_top` | `22` | 22 | mm |  | Stem width at the pad (X) |
| 51 | `stem_base` | `32` | 32 | mm |  | Stem width at the base (taper for strength) |
| 52 | `stem_t` | `12` | 12 | mm |  | Stem thickness (behind the pad back plane) |
| 53 | `stem_r` | `stem_t / 3` | 4 | mm |  | Round on the 4 long stem edges |
| 54 | `stem_blend` | `8` | 8 | mm |  | Fillet where the stem flows into the base |
| 55 | `stem_y` | `10` | 10 | mm |  | Y of stem front face at base top (pad back plane starts here) |
| 56 | `pad_back` | `3` | 3 | mm |  | Pad material behind the puck |
| 57 | `pad_d` | `mag_d + 2 * wall` | 63.4 | mm |  | Pad diameter |
| 58 | `pad_t` | `mag_t + pad_back` | 7.5 | mm |  | Pad thickness |
| 59 | `hub_d` | `pad_d * 0.6` | 38.04 | mm |  | Round hub behind the pad that the stem grows from |
| 60 | `hub_t` | `stem_t` | 12 | mm |  | Hub depth behind the pad (flush with stem back) |
| 61 | `pad_pocket` | `mag_d + 2 * fit` | 55.7 | mm |  | Pocket for MagSafe puck (press fit) |
| 62 | `pad_z` | `phone_h / 2 + base_h + lift` | 126.805 | mm |  | Pad centre height above table |
| 63 | `pad_y` | `stem_y + (pad_z - base_h) * tan(tilt)` | 38.082 | mm |  | Pad back-face centre Y |
| 64 | `stem_len` | `(pad_z - base_h) / cos(tilt)` | 108.502 | mm |  | Stem front edge length, base top to pad centre |
| 65 | `pods_x` | `55` | 55 | mm | yes | AirPods cradle centre X (right) |
| 66 | `watch_x` | `-pods_x` | -55 | mm |  | Watch post centre X (left, mirrors cradle) |
| 67 | `front_y` | `-15` | -15 | mm |  | Y of watch post and AirPods cradle centres |
| 68 | `watch_z` | `60` | 60 | mm | yes | Watch puck centre height above table |
| 69 | `post_d` | `watch_d + 2 * wall` | 35.5 | mm |  | Watch post diameter |
| 70 | `post_h` | `watch_z + watch_d / 2 + wall` | 77.75 | mm |  | Watch post top height above table |
| 71 | `post_pocket` | `watch_d + 2 * fit` | 27.8 | mm |  | Pocket for watch puck (press fit) |
| 72 | `chin_z` | `watch_z - watch_w / 2` | 40.5 | mm |  | Chin rest top: watch case sits here |
| 73 | `chin_d` | `8` | 8 | mm |  | Chin rest reach out of the post front |
| 74 | `chin_t` | `wall` | 4 | mm |  | Chin rest lip thickness (earlier fix: not thinner than wall) |
| 75 | `chin_w` | `22` | 22 | mm |  | Chin rest width (X) |
| 76 | `post_face` | `front_y - post_d / 2 + 1.5` | -31.25 | mm |  | Y of the watch puck face (plane for pocket and chin) |
| 77 | `well_depth` | `15` | 15 | mm | yes | Depth the AirPods case sits in the cradle |
| 78 | `well_z` | `plug_l - plug_tip + bend_r + cable_d / 2` | 30.1 | mm |  | Cradle floor height (earlier fix: room for plug + bend) |
| 79 | `cradle_h` | `well_z + well_depth` | 45.1 | mm |  | Cradle top height above table |
| 80 | `well_l` | `pods_w + 2 * gap` | 61.6 | mm |  | AirPods well length |
| 81 | `well_w` | `pods_t + 2 * gap` | 22.7 | mm |  | AirPods well depth (Y) |
| 82 | `cradle_l` | `well_l + 2 * wall` | 69.6 | mm |  | Cradle outer length |
| 83 | `cradle_w` | `well_w + 2 * wall` | 30.7 | mm |  | Cradle outer depth (Y) |
| 84 | `usb_w` | `plug_w + 2 * fit` | 12.65 | mm |  | Plug shaft width |
| 85 | `usb_t` | `plug_t + 2 * fit` | 6.8 | mm |  | Plug shaft thickness |
| 86 | `watch_hole_z` | `watch_z - post_pocket / 2 + usb_t / 2` | 49.5 | mm |  | Watch cable hole centre height (at pocket bottom rim) |
| 87 | `pad_hole_r` | `pad_pocket / 2 - usb_t / 2` | 24.45 | mm |  | MagSafe cable hole centre below pad centre (at pocket rim) |
| 88 | `bend_h` | `well_z - (plug_l - plug_tip)` | 16.1 | mm |  | Height of cable bend pocket under the AirPods plug |
| 89 | `foot_x` | `base_l / 2 - 30` | 80 | mm |  | Foot centre X (both sides) |
| 90 | `foot_y` | `base_w / 2 - 20` | 30 | mm |  | Foot centre Y (front and back) |
| 91 | `foot_depth` | `foot_t - foot_up` | 2 | mm |  | Foot pocket depth |
| 92 | `cam_gap` | `mag_y - pad_d / 2 - cam_in - cam_h` | 1.505 | mm |  | CHECK > 0: camera plateau clears pad |
| 93 | `port_gap` | `pad_z - phone_h / 2 * cos(tilt) - base_h` | 32.549 | mm |  | CHECK > 0: portrait phone above base |
| 94 | `land_gap` | `pad_z - phone_w / 2 * cos(tilt) - post_h` | 14.547 | mm |  | CHECK > 0: landscape phone above watch post |
| 95 | `pods_gap` | `pad_z - phone_w / 2 * cos(tilt) - well_z - pods_h` | 16.997 | mm |  | CHECK > 0: landscape phone above AirPods |

## Removed parameters

| Old | Replaced by |
|---|---|
| `view_angle` | pad_tilt (lean from vertical, not view angle) |
| `lip_h` | none (no ledge: MagSafe holds the phone) |
| `ledge_z` | pad_z |
| `rest_margin` | none |
| `bay_w` | cradle_l |
| `slot_w` | none (no phone slot) |
| `case_t` | none |
| `chan_y` | none (underside wiring simplified) |
| `w_hole_y` | none (watch cable runs off the back) |
| `s_hole_y` | none (MagSafe cable runs off the back) |
| `exit_w` | AirPods channel only (cable_w) |
| `exit_h` | cable_w |

## Checks

These four must stay above 0. The script warns if one is not.

- `cam_gap` = 1.505 mm
- `port_gap` = 32.549 mm
- `land_gap` = 14.547 mm
- `pods_gap` = 16.997 mm

## Renamed (old name -> new name)

Run `RenameParameters` once in an existing design; Fusion updates every feature that uses them.

| Old | New |
|---|---|
| `phone_corner_r` | `phone_r` |
| `phone_edge_r` | `phone_edge` |
| `cam_inset` | `cam_in` |
| `magsafe_y` | `mag_y` |
| `puck_d` | `mag_d` |
| `puck_t` | `mag_t` |
| `watch_case_w` | `watch_w` |
| `clearance` | `gap` |
| `fillet_r` | `r_small` |
| `soft_r` | `r_soft` |
| `foot_gap` | `foot_up` |
| `cable_w` | `chan_w` |
| `cable_g` | `groove_w` |
| `base_t` | `base_h` |
| `base_chamfer` | `base_cham` |
| `plate_skin` | `plate_top` |
| `pad_tilt` | `tilt` |
| `float_gap` | `lift` |
| `stem_w` | `stem_top` |
| `stem_w_foot` | `stem_base` |
| `foot_blend_r` | `stem_blend` |
| `pad_skin` | `pad_back` |
| `puck_pocket_d` | `pad_pocket` |
| `watch_pocket_d` | `post_pocket` |
| `watch_face_y` | `post_face` |
| `pods_well_d` | `well_depth` |
| `pods_floor_z` | `well_z` |
| `pods_top_z` | `cradle_h` |
| `well_t` | `well_w` |
| `cradle_t` | `cradle_w` |
| `plug_hole_w` | `usb_w` |
| `plug_hole_t` | `usb_t` |
| `w_hole_z` | `watch_hole_z` |
| `mag_hole_r` | `pad_hole_r` |
| `relief_h` | `bend_h` |
| `foot_pocket` | `foot_depth` |
| `portrait_gap` | `port_gap` |
| `land_gap_pods` | `pods_gap` |
