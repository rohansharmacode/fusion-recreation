# Floating-pad dock: user parameters

88 parameters, 22 starred. Generated from `params_model.py` (run `python3 build_table.py`).
Driving = typed number. Derived = expression; the Value column is what Fusion should show.

| # | Name | Expression | Value | Unit | Star | Comment |
|---|---|---|---|---|---|---|
| 1 | `phone_h` | `149.61` | 149.61 | mm | yes | Phone height |
| 2 | `phone_w` | `71.45` | 71.45 | mm | yes | Phone width |
| 3 | `phone_t` | `8.25` | 8.25 | mm | yes | Phone thickness |
| 4 | `phone_r` | `12.8` | 12.8 | mm |  | Phone corner radius |
| 5 | `phone_edge` | `2.3` | 2.3 | mm |  | Phone edge radius |
| 6 | `bezel` | `2.44` | 2.44 | mm |  | Screen border |
| 7 | `cam_w` | `38.2` | 38.2 | mm |  | Camera bump width |
| 8 | `cam_h` | `36.9` | 36.9 | mm |  | Camera bump height |
| 9 | `cam_t` | `2.05` | 2.05 | mm |  | Camera bump thickness |
| 10 | `cam_in` | `4.7` | 4.7 | mm |  | Camera bump inset from phone edge |
| 11 | `lens_d` | `16.2` | 16.2 | mm |  | Camera lens diameter |
| 12 | `flash_d` | `6.92` | 6.92 | mm |  | Flash diameter |
| 13 | `mag_y` | `phone_h / 2` | 74.805 | mm |  | Phone magnet centre from top edge |
| 14 | `mag_d` | `55.4` | 55.4 | mm | yes | MagSafe charger diameter |
| 15 | `mag_t` | `4.5` | 4.5 | mm | yes | MagSafe charger thickness |
| 16 | `watch_d` | `27.5` | 27.5 | mm | yes | Watch charger diameter |
| 17 | `watch_t` | `7` | 7 | mm | yes | Watch charger thickness |
| 18 | `watch_w` | `39` | 39 | mm |  | Watch case width |
| 19 | `pods_w` | `60.6` | 60.6 | mm | yes | AirPods case width |
| 20 | `pods_t` | `21.7` | 21.7 | mm | yes | AirPods case depth |
| 21 | `pods_h` | `45.2` | 45.2 | mm | yes | AirPods case height |
| 22 | `plug_tip` | `6.65` | 6.65 | mm |  | USB-C plug tip length |
| 23 | `plug_w` | `12.35` | 12.35 | mm |  | USB-C plug width |
| 24 | `plug_t` | `6.5` | 6.5 | mm |  | USB-C plug thickness |
| 25 | `plug_l` | `plug_tip + 14` | 20.65 | mm |  | USB-C plug total length |
| 26 | `cable_d` | `4.6` | 4.6 | mm |  | Cable diameter |
| 27 | `gap` | `0.5` | 0.5 | mm | yes | Loose gap each side |
| 28 | `fit` | `0.15` | 0.15 | mm | yes | Tight press-fit gap each side |
| 29 | `wall` | `4` | 4 | mm | yes | Minimum wall thickness |
| 30 | `r_small` | `2` | 2 | mm |  | Small edge round |
| 31 | `r_soft` | `3` | 3 | mm | yes | Soft edge round |
| 32 | `foot_d` | `10` | 10 | mm |  | Rubber foot diameter |
| 33 | `foot_t` | `3` | 3 | mm |  | Rubber foot thickness |
| 34 | `foot_up` | `1` | 1 | mm |  | How far feet stick out |
| 35 | `groove_w` | `cable_d + gap` | 5.1 | mm |  | Cable groove width |
| 36 | `bend_r` | `3 * cable_d` | 13.8 | mm |  | Smallest cable bend |
| 37 | `base_l` | `220` | 220 | mm | yes | Base length |
| 38 | `base_w` | `100` | 100 | mm | yes | Base depth |
| 39 | `base_h` | `22` | 22 | mm | yes | Base height |
| 40 | `base_r` | `base_w / 2` | 50 | mm |  | Base end radius |
| 41 | `base_cham` | `3` | 3 | mm |  | Base bottom chamfer |
| 42 | `tilt` | `15` | 15 | deg | yes | Pad lean back angle |
| 43 | `lift` | `30` | 30 | mm | yes | Extra lift so the phone floats |
| 44 | `stem_top` | `22` | 22 | mm |  | Stem width at the pad |
| 45 | `stem_base` | `32` | 32 | mm |  | Stem width at the base |
| 46 | `stem_t` | `12` | 12 | mm |  | Stem thickness |
| 47 | `stem_r` | `stem_t / 3` | 4 | mm |  | Stem edge round |
| 48 | `stem_blend` | `8` | 8 | mm |  | Round where stem meets base |
| 49 | `stem_y` | `10` | 10 | mm |  | Stem position front to back |
| 50 | `pad_back` | `3` | 3 | mm |  | Pad material behind the charger |
| 51 | `pad_d` | `mag_d + 2 * wall` | 63.4 | mm |  | Pad diameter |
| 52 | `pad_t` | `mag_t + pad_back` | 7.5 | mm |  | Pad thickness |
| 53 | `hub_d` | `pad_d * 0.6` | 38.04 | mm |  | Hub diameter behind the pad |
| 54 | `hub_t` | `stem_t` | 12 | mm |  | Hub depth behind the pad |
| 55 | `pad_pocket` | `mag_d + 2 * fit` | 55.7 | mm |  | MagSafe pocket diameter |
| 56 | `pad_z` | `phone_h / 2 + base_h + lift` | 126.805 | mm |  | Pad centre height |
| 57 | `pad_y` | `stem_y + (pad_z - base_h) * tan(tilt)` | 38.082 | mm |  | Pad centre front to back |
| 58 | `stem_len` | `(pad_z - base_h) / cos(tilt)` | 108.502 | mm |  | Stem length |
| 59 | `pods_x` | `55` | 55 | mm | yes | AirPods cradle position |
| 60 | `watch_x` | `-pods_x` | -55 | mm |  | Watch post position |
| 61 | `front_y` | `-15` | -15 | mm |  | Post and cradle position front to back |
| 62 | `watch_z` | `60` | 60 | mm | yes | Watch charger height |
| 63 | `post_d` | `watch_d + 2 * wall` | 35.5 | mm |  | Watch post diameter |
| 64 | `post_h` | `watch_z + watch_d / 2 + wall` | 77.75 | mm |  | Watch post height |
| 65 | `post_pocket` | `watch_d + 2 * fit` | 27.8 | mm |  | Watch charger pocket diameter |
| 66 | `chin_z` | `watch_z - watch_w / 2` | 40.5 | mm |  | Chin rest height |
| 67 | `chin_d` | `8` | 8 | mm |  | Chin rest depth |
| 68 | `chin_t` | `wall` | 4 | mm |  | Chin rest thickness |
| 69 | `chin_w` | `22` | 22 | mm |  | Chin rest width |
| 70 | `post_face` | `front_y - post_d / 2 + 1.5` | -31.25 | mm |  | Watch pocket face position |
| 71 | `well_depth` | `15` | 15 | mm | yes | AirPods well depth |
| 72 | `well_z` | `plug_l - plug_tip + bend_r + cable_d / 2` | 30.1 | mm |  | AirPods well floor height |
| 73 | `cradle_h` | `well_z + well_depth` | 45.1 | mm |  | AirPods cradle height |
| 74 | `well_l` | `pods_w + 2 * gap` | 61.6 | mm |  | AirPods well length |
| 75 | `well_w` | `pods_t + 2 * gap` | 22.7 | mm |  | AirPods well width |
| 76 | `cradle_l` | `well_l + 2 * wall` | 69.6 | mm |  | AirPods cradle length |
| 77 | `cradle_w` | `well_w + 2 * wall` | 30.7 | mm |  | AirPods cradle width |
| 78 | `usb_w` | `plug_w + 2 * fit` | 12.65 | mm |  | Cable hole width |
| 79 | `usb_t` | `plug_t + 2 * fit` | 6.8 | mm |  | Cable hole height |
| 80 | `watch_hole_z` | `watch_z - post_pocket / 2 + usb_t / 2` | 49.5 | mm |  | Watch cable hole height |
| 81 | `pad_hole_r` | `pad_pocket / 2 - usb_t / 2` | 24.45 | mm |  | MagSafe cable hole position |
| 82 | `foot_x` | `base_l / 2 - 30` | 80 | mm |  | Foot position side to side |
| 83 | `foot_y` | `base_w / 2 - 20` | 30 | mm |  | Foot position front to back |
| 84 | `foot_depth` | `foot_t - foot_up` | 2 | mm |  | Foot pocket depth |
| 85 | `cam_gap` | `mag_y - pad_d / 2 - cam_in - cam_h` | 1.505 | mm |  | Check: camera clears pad |
| 86 | `port_gap` | `pad_z - phone_h / 2 * cos(tilt) - base_h` | 32.549 | mm |  | Check: upright phone clears base |
| 87 | `land_gap` | `pad_z - phone_w / 2 * cos(tilt) - post_h` | 14.547 | mm |  | Check: sideways phone clears watch post |
| 88 | `pods_gap` | `pad_z - phone_w / 2 * cos(tilt) - well_z - pods_h` | 16.997 | mm |  | Check: sideways phone clears AirPods |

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
| `exit_h` | none |
| `plate_l` | none (no steel plate) |
| `plate_w` | none (no steel plate) |
| `plate_t` | none (no steel plate) |
| `plate_y` | none (no steel plate) |
| `plate_top` | none (no steel plate) |
| `bend_h` | none (blind plug socket, no bend pocket) |
| `chan_w` | none (no underside channel) |

## Checks

These four must stay above 0. The script warns if one is not.

- `cam_gap` = 1.505 mm
- `port_gap` = 32.549 mm
- `land_gap` = 14.547 mm
- `pods_gap` = 16.997 mm

## Renamed (old name -> new name)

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
| `cable_g` | `groove_w` |
| `base_t` | `base_h` |
| `base_chamfer` | `base_cham` |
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
| `foot_pocket` | `foot_depth` |
| `portrait_gap` | `port_gap` |
| `land_gap_pods` | `pods_gap` |

## Sources

Phone and camera: Apple accessory design drawing for iPhone 16 Pro. MagSafe charger: ChargerLab teardown. Watch case and AirPods case: Apple tech specs. USB-C plug: USB-IF specification.
