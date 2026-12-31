#!/usr/bin/env python3
"""
Generate a clean, fully-wired KiCad schematic and neat 2-layer PCB layout
for an Intelligent DC Power Distribution & Fault Protection PCB (12V-24V, 4-CH eFuse).
Compatible with KiCad 7.0+ through KiCad 10.0.9.
"""

import json
import os
import uuid

OUT_DIR = "/home/antigravity/smart_dc_pdu"


def uid():
    return str(uuid.uuid4())


def write_pro():
    pro = {
        "board": {
            "design_settings": {
                "defaults": {
                    "board_outline_line_width": 0.15,
                    "copper_line_width": 0.25,
                    "copper_text_size_h": 1.5,
                    "copper_text_size_v": 1.5,
                    "copper_text_thickness": 0.3,
                    "silk_line_width": 0.12,
                    "silk_text_size_h": 1.0,
                    "silk_text_size_v": 1.0,
                    "silk_text_thickness": 0.15,
                },
                "rules": {
                    "min_clearance": 0.2,
                    "min_track_width": 0.2,
                    "min_via_diameter": 0.6,
                    "min_via_drill": 0.3,
                },
            }
        },
        "meta": {"filename": "smart_dc_pdu.kicad_pro", "version": 1},
        "net_settings": {
            "classes": [
                {
                    "bus_width": 12,
                    "clearance": 0.2,
                    "diff_pair_gap": 0.25,
                    "diff_pair_via_gap": 0.25,
                    "diff_pair_width": 0.2,
                    "line_style": 0,
                    "microvia_diameter": 0.3,
                    "microvia_drill": 0.1,
                    "name": "Default",
                    "pcb_color": "rgba(0, 0, 0, 0.000)",
                    "schematic_color": "rgba(0, 0, 0, 0.000)",
                    "track_width": 0.25,
                    "via_diameter": 0.8,
                    "via_drill": 0.4,
                    "wire_width": 6,
                },
                {
                    "bus_width": 12,
                    "clearance": 0.25,
                    "diff_pair_gap": 0.25,
                    "diff_pair_via_gap": 0.25,
                    "diff_pair_width": 0.2,
                    "line_style": 0,
                    "microvia_diameter": 0.3,
                    "microvia_drill": 0.1,
                    "name": "Power",
                    "pcb_color": "rgba(0, 0, 0, 0.000)",
                    "schematic_color": "rgba(0, 0, 0, 0.000)",
                    "track_width": 1.2,
                    "via_diameter": 1.0,
                    "via_drill": 0.5,
                    "wire_width": 6,
                },
            ]
        },
        "schematic": {"legacy_lib_dir": "", "legacy_lib_list": []},
        "sheets": [[uid(), "Root"]],
        "text_variables": {},
    }
    with open(os.path.join(OUT_DIR, "smart_dc_pdu.kicad_pro"), "w") as f:
        json.dump(pro, f, indent=2)


# ---------------------------------------------------------------------------
# SCHEMATIC GENERATOR
# All coordinates in mm on A3 sheet (420 x 297).
# Note: In KiCad schematic, symbol-local +Y points UP, while sheet +Y points DOWN.
# So a pin at local (px, py) on an unrotated symbol at (sx, sy) is at (sx + px, sy - py).
# When rotated 90 deg CCW (angle=90), local (px, py) maps to sheet (sx - py, sy - px).
# ---------------------------------------------------------------------------

def sch_lib_symbols():
    return """
  (lib_symbols
    (symbol "Device:R" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "R" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "R" (at 0 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at -1.778 0 90) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "R_0_1"
        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "R_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:Fuse" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "F" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Fuse" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Fuse_0_1"
        (rectangle (start -2.54 -1.016) (end 2.54 1.016) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy -2.54 0) (xy 2.54 0)) (stroke (width 0.1524) (type default)) (fill (type none)))
      )
      (symbol "Fuse_1_1"
        (pin passive line (at -5.08 0 0) (length 2.54) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 5.08 0 180) (length 2.54) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:C" (pin_numbers hide) (pin_names (offset 0.254)) (in_bom yes) (on_board yes)
      (property "Reference" "C" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "C" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "" (at 0.9652 -3.81 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "C_0_1"
        (polyline (pts (xy -2.032 -0.762) (xy 2.032 -0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 0.762) (xy 2.032 0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
      )
      (symbol "C_1_1"
        (pin passive line (at 0 3.81 270) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:LED" (pin_numbers hide) (pin_names (offset 0.508) hide) (in_bom yes) (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "LED" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "LED_0_1"
        (polyline (pts (xy -1.27 -1.27) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 1.27 -1.27) (xy 1.27 1.27) (xy -1.27 0) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "LED_1_1"
        (pin passive line (at -3.81 0 0) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Device:D_TVS" (pin_numbers hide) (pin_names (offset 0.508) hide) (in_bom yes) (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "SMBJ28A" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "D_TVS_0_1"
        (polyline (pts (xy -1.27 -1.27) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 1.27 -1.27) (xy 1.27 1.27) (xy -1.27 0) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
      )
      (symbol "D_TVS_1_1"
        (pin passive line (at -3.81 0 0) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Regulator_Linear:LDO_3V3" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "U" (at 0 5.08 0) (effects (font (size 1.27 1.27))))
      (property "Value" "LM2936-3.3" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "LDO_3V3_1_1"
        (rectangle (start -5.08 3.81) (end 5.08 -3.81) (stroke (width 0.254) (type default)) (fill (type background)))
        (pin power_in line (at -7.62 2.54 0) (length 2.54) (name "VI" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin power_in line (at 0 -6.35 90) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
        (pin power_out line (at 7.62 2.54 180) (length 2.54) (name "VO" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Power_Management:eFuse_Smart" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "U" (at 0 7.62 0) (effects (font (size 1.27 1.27))))
      (property "Value" "TPS25940" (at 0 -7.62 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "eFuse_Smart_1_1"
        (rectangle (start -7.62 6.35) (end 7.62 -6.35) (stroke (width 0.254) (type default)) (fill (type background)))
        (pin power_in line (at -10.16 2.54 0) (length 2.54) (name "IN" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin input line (at -10.16 0 0) (length 2.54) (name "EN" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
        (pin output line (at -10.16 -2.54 0) (length 2.54) (name "FLT" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
        (pin power_out line (at 10.16 2.54 180) (length 2.54) (name "OUT" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 10.16 -2.54 180) (length 2.54) (name "ILIM" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
        (pin power_in line (at 0 -8.89 90) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "6" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Connector:Screw_Terminal_01x02" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 5.08 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Screw_Terminal_01x02" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Screw_Terminal_01x02_1_1"
        (rectangle (start -2.54 3.81) (end 2.54 -3.81) (stroke (width 0.254) (type default)) (fill (type background)))
        (pin passive line (at -5.08 2.54 0) (length 2.54) (name "+" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at -5.08 -2.54 0) (length 2.54) (name "-" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Connector:Conn_01x10_Ctrl" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 13.97 0) (effects (font (size 1.27 1.27))))
      (property "Value" "CTRL_BUS" (at 0 -13.97 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Conn_01x10_Ctrl_1_1"
        (rectangle (start -5.08 12.7) (end 5.08 -12.7) (stroke (width 0.254) (type default)) (fill (type background)))
        (pin power_in line (at 7.62 10.16 180) (length 2.54) (name "3V3" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 7.62 180) (length 2.54) (name "EN1" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 5.08 180) (length 2.54) (name "FLT1" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 2.54 180) (length 2.54) (name "EN2" (effects (font (size 1.27 1.27)))) (number "4" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 0 180) (length 2.54) (name "FLT2" (effects (font (size 1.27 1.27)))) (number "5" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 -2.54 180) (length 2.54) (name "EN3" (effects (font (size 1.27 1.27)))) (number "6" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 -5.08 180) (length 2.54) (name "FLT3" (effects (font (size 1.27 1.27)))) (number "7" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 -7.62 180) (length 2.54) (name "EN4" (effects (font (size 1.27 1.27)))) (number "8" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 7.62 -10.16 180) (length 2.54) (name "FLT4" (effects (font (size 1.27 1.27)))) (number "9" (effects (font (size 1.27 1.27)))))
        (pin power_in line (at 0 -15.24 90) (length 2.54) (name "GND" (effects (font (size 1.27 1.27)))) (number "10" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "power:GND" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#PWR" (at 0 -6.35 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "GND" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "GND_0_1"
        (polyline (pts (xy 0 0) (xy 0 -1.27) (xy 1.27 -1.27) (xy 0 -2.54) (xy -1.27 -1.27) (xy 0 -1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
      (symbol "GND_1_1"
        (pin power_in line (at 0 0 270) (length 0) (name "GND" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "power:PWR_FLAG" (power) (pin_names (offset 0)) (in_bom yes) (on_board yes)
      (property "Reference" "#FLG" (at 0 1.905 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "PWR_FLAG" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "PWR_FLAG_0_0"
        (pin power_out line (at 0 0 90) (length 0) (name "pwr" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
      )
      (symbol "PWR_FLAG_0_1"
        (polyline (pts (xy 0 0) (xy 0 1.27) (xy -1.016 1.905) (xy 0 2.54) (xy 1.016 1.905) (xy 0 1.27)) (stroke (width 0) (type default)) (fill (type none)))
      )
    )
  )"""


def sym(lib_id, ref, val, fp, x, y, angle=0, pins=2, ref_off=(0, -5.08), val_off=(0, 5.08)):
    s = f"""
  (symbol (lib_id "{lib_id}") (at {x} {y} {angle}) (unit 1)
    (in_bom yes) (on_board yes) (dnp no)
    (uuid "{uid()}")
    (property "Reference" "{ref}" (at {x + ref_off[0]} {y + ref_off[1]} 0) (effects (font (size 1.27 1.27)){" hide" if ref.startswith("#") else ""}))
    (property "Value" "{val}" (at {x + val_off[0]} {y + val_off[1]} 0) (effects (font (size 1.27 1.27))))
    (property "Footprint" "{fp}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide))"""
    for p in range(1, pins + 1):
        s += f'\n    (pin "{p}" (uuid "{uid()}"))'
    s += "\n  )"
    return s


def wire(x1, y1, x2, y2):
    return f'  (wire (pts (xy {x1} {y1}) (xy {x2} {y2})) (stroke (width 0) (type default)) (uuid "{uid()}"))'


def junc(x, y):
    return f'  (junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid "{uid()}"))'


def lbl(name, x, y, angle=0):
    return f'  (label "{name}" (at {x} {y} {angle}) (fields_autoplaced) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid()}"))'


def write_sch():
    parts = [
        f'(kicad_sch (version 20230121) (generator eeschema)\n  (uuid "{uid()}")\n  (paper "A3")',
        '  (title_block\n    (title "Intelligent DC Power Distribution & Fault Protection PCB")\n    (date "2026-12-30")\n    (rev "2.0")\n    (company "SmartPDU")\n  )',
        sch_lib_symbols(),
        '  (text "1. INPUT SURGE & OVERCURRENT PROTECTION (12V-24V DC)" (at 25.4 22.86 0) (effects (font (size 1.8 1.8) bold) (justify left)))',
        '  (text "2. 3.3V LOGIC SUPPLY" (at 114.3 22.86 0) (effects (font (size 1.8 1.8) bold) (justify left)))',
        '  (text "3. INTELLIGENT CONTROLLER BUS" (at 25.4 109.22 0) (effects (font (size 1.8 1.8) bold) (justify left)))',
        '  (text "4. 4-CHANNEL SMART eFUSE OUTPUTS & FAULT PROTECTION" (at 185.42 22.86 0) (effects (font (size 1.8 1.8) bold) (justify left)))',
    ]

    # --- SECTION 1: Input Terminal J1, Fuse F1, TVS D1, Caps C1, C2 ---
    # J1 at (40.64, 43.18): Pin 1 (+) at (35.56, 40.64), Pin 2 (-) at (35.56, 45.72)
    parts.append(sym("Connector:Screw_Terminal_01x02", "J1", "DC_IN_12-24V", "TerminalBlock_Phoenix:MKDS_1x02_P5.08mm", 40.64, 43.18, 0, 2, (0, -6.35), (0, 6.35)))
    # Wire J1 Pin 1 (+) left to (27.94, 40.64), up to VIN_RAW rail y=33.02, right to F1
    parts.append(wire(35.56, 40.64, 27.94, 40.64))
    parts.append(wire(27.94, 40.64, 27.94, 33.02))
    parts.append(wire(27.94, 33.02, 48.26, 33.02))
    parts.append(lbl("VIN_RAW", 33.02, 33.02))
    parts.append(sym("power:PWR_FLAG", "#FLG01", "PWR_FLAG", "", 27.94, 33.02, 0, 1))

    # J1 Pin 2 (-) at (35.56, 45.72) -> down to GND bus y=60.96
    parts.append(wire(35.56, 45.72, 27.94, 45.72))
    parts.append(wire(27.94, 45.72, 27.94, 60.96))
    parts.append(wire(27.94, 60.96, 175.26, 60.96))  # Main GND bus across Section 1 & 2
    parts.append(sym("power:GND", "#PWR01", "GND", "", 27.94, 60.96, 0, 1))
    parts.append(sym("power:PWR_FLAG", "#FLG02", "PWR_FLAG", "", 33.02, 60.96, 0, 1))
    parts.append(junc(33.02, 60.96))

    # Fuse F1 at (53.34, 33.02): Pin 1 at (48.26, 33.02), Pin 2 at (58.42, 33.02)
    parts.append(sym("Device:Fuse", "F1", "10A_FUSE", "Fuse:Fuse_1812_4532Metric", 53.34, 33.02, 0, 2, (0, -3.81), (0, 3.81)))
    # Protected VIN bus from F1 Pin 2 (58.42, 33.02) across to Section 2 & 4
    parts.append(wire(58.42, 33.02, 193.04, 33.02))
    parts.append(lbl("VIN_PROT", 63.5, 33.02))

    # TVS D1 at (71.12, 46.99) angle=270 (K up at y=43.18, A down at y=50.80)
    # Wait: at angle=90, K(-3.81,0) -> (0, +3.81) in local -> y - 3.81 (UP)! Let's verify:
    # Standard KiCad CCW rotation 90 deg: (x', y') = (-y, x). For K(-3.81, 0): x'=0, y'=-3.81. Sheet: (sx + x', sy - y') = (sx, sy + 3.81) DOWN.
    # For angle=270: (x', y') = (y, -x). For K(-3.81, 0): x'=0, y'=+3.81. Sheet: (sx, sy - 3.81) UP!
    parts.append(sym("Device:D_TVS", "D1", "SMBJ28A", "Diode_SMD:D_SMB", 71.12, 46.99, 270, 2, (3.81, 0), (3.81, 2.54)))
    parts.append(wire(71.12, 43.18, 71.12, 33.02))
    parts.append(junc(71.12, 33.02))
    parts.append(wire(71.12, 50.80, 71.12, 60.96))
    parts.append(junc(71.12, 60.96))

    # Bulk Cap C1 at (83.82, 46.99): Pin 1 at (83.82, 43.18), Pin 2 at (83.82, 50.80)
    parts.append(sym("Device:C", "C1", "100uF_50V", "Capacitor_SMD:CP_Elec_8x10", 83.82, 46.99, 0, 2, (2.54, -2.54), (2.54, 2.54)))
    parts.append(wire(83.82, 43.18, 83.82, 33.02))
    parts.append(junc(83.82, 33.02))
    parts.append(wire(83.82, 50.80, 83.82, 60.96))
    parts.append(junc(83.82, 60.96))

    # Decoupling Cap C2 at (99.06, 46.99)
    parts.append(sym("Device:C", "C2", "100nF_50V", "Capacitor_SMD:C_0805_2012Metric", 99.06, 46.99, 0, 2, (2.54, -2.54), (2.54, 2.54)))
    parts.append(wire(99.06, 43.18, 99.06, 33.02))
    parts.append(junc(99.06, 33.02))
    parts.append(wire(99.06, 50.80, 99.06, 60.96))
    parts.append(junc(99.06, 60.96))

    # --- SECTION 2: 3.3V Regulator U1 + C3 + C4 + Power LED R1/D2 ---
    # U1 at (132.08, 40.64): Pin 1 VI at (124.46, 38.10), Pin 2 GND at (132.08, 46.99), Pin 3 VO at (139.70, 38.10)
    parts.append(sym("Regulator_Linear:LDO_3V3", "U1", "LM2936-3.3", "Package_TO_SOT_SMD:SOT-223-3_TabPin2", 132.08, 40.64, 0, 3, (0, -6.35), (0, 8.89)))
    parts.append(wire(124.46, 38.10, 119.38, 38.10))
    parts.append(wire(119.38, 38.10, 119.38, 33.02))
    parts.append(junc(119.38, 33.02))
    parts.append(wire(132.08, 46.99, 132.08, 60.96))
    parts.append(junc(132.08, 60.96))
    parts.append(wire(139.70, 38.10, 165.10, 38.10))
    parts.append(lbl("+3V3", 147.32, 38.10))

    # C3 (1uF) on +3V3 at (152.40, 49.53)
    parts.append(sym("Device:C", "C3", "1uF_16V", "Capacitor_SMD:C_0805_2012Metric", 152.40, 49.53, 0, 2, (2.54, -2.54), (2.54, 2.54)))
    parts.append(wire(152.40, 45.72, 152.40, 38.10))
    parts.append(junc(152.40, 38.10))
    parts.append(wire(152.40, 53.34, 152.40, 60.96))
    parts.append(junc(152.40, 60.96))

    # Power LED R1 (1k) at (165.10, 44.45) + D2 (PWR_GREEN) at (165.10, 54.61) angle=90 (A up at 50.80, K down at 58.42)
    parts.append(sym("Device:R", "R1", "1k", "Resistor_SMD:R_0603_1608Metric", 165.10, 44.45, 0, 2, (2.54, -1.27), (2.54, 1.27)))
    parts.append(wire(165.10, 40.64, 165.10, 38.10))
    parts.append(sym("Device:LED", "D2", "PWR_GREEN", "LED_SMD:LED_0603_1608Metric", 165.10, 54.61, 90, 2, (2.54, -1.27), (2.54, 1.27)))
    parts.append(wire(165.10, 48.26, 165.10, 50.80))
    parts.append(wire(165.10, 58.42, 165.10, 60.96))
    parts.append(junc(165.10, 60.96))

    # --- SECTION 3: Intelligent Controller Header J6 ---
    # J6 at (50.80, 134.62) with physical orthogonal wires to U2..U5
    parts.append(sym("Connector:Conn_01x10_Ctrl", "J6", "CTRL_BUS", "Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical", 50.80, 134.62, 0, 10, (0, -15.24), (0, 17.78)))
    # Pin 1: +3V3 label
    py_3v3 = 134.62 - 10.16
    parts.append(wire(58.42, py_3v3, 73.66, py_3v3))
    parts.append(lbl("+3V3", 63.50, py_3v3))
    # Pins 2..9: EN1, FLT1, EN2, FLT2, EN3, FLT3, EN4, FLT4 wired physically to U2..U5!
    for ch_idx in range(4):
        y_ch = 50.80 + ch_idx * 50.80
        py_en = 134.62 - (10.16 - (1 + ch_idx * 2) * 2.54)
        py_flt = 134.62 - (10.16 - (2 + ch_idx * 2) * 2.54)
        x_en = 149.86 + ch_idx * 5.08
        x_flt = 152.40 + ch_idx * 5.08
        # Wire EN(ch) from J6 -> x_en -> y_ch -> U(ch+2) EN (208.28, y_ch)
        parts.append(wire(58.42, py_en, x_en, py_en))
        parts.append(wire(x_en, py_en, x_en, y_ch))
        parts.append(wire(x_en, y_ch, 198.12, y_ch))
        parts.append(lbl(f"EN{ch_idx+1}", 63.50, py_en))
        # Wire FLT(ch) from J6 -> x_flt -> y_ch+2.54 -> U(ch+2) FLT (208.28, y_ch+2.54)
        parts.append(wire(58.42, py_flt, x_flt, py_flt))
        parts.append(wire(x_flt, py_flt, x_flt, y_ch + 2.54))
        parts.append(wire(x_flt, y_ch + 2.54, 198.12, y_ch + 2.54))
        parts.append(lbl(f"FLT{ch_idx+1}", 63.50, py_flt))
    # J6 Pin 10 GND at (50.80, 134.62 + 15.24 = 149.86)
    parts.append(wire(50.80, 149.86, 50.80, 154.94))
    parts.append(sym("power:GND", "#PWR02", "GND", "", 50.80, 154.94, 0, 1))

    # --- SECTION 4: 4-Channel Smart eFuse Distribution ---
    # Vertical VIN_PROT trunk at x=193.04 from y=33.02 down to y=200.66
    parts.append(wire(193.04, 33.02, 193.04, 200.66))

    for idx in range(4):
        ch = idx + 1
        y_ch = 50.80 + idx * 50.80  # 50.80, 101.60, 152.40, 203.20

        # Smart eFuse IC U(ch+1) at (218.44, y_ch)
        # Pins:
        # 1 IN: (208.28, y_ch - 2.54)
        # 2 EN: (208.28, y_ch)
        # 3 FLT: (208.28, y_ch + 2.54)
        # 4 OUT: (228.60, y_ch - 2.54)
        # 5 ILIM: (228.60, y_ch + 2.54)
        # 6 GND: (218.44, y_ch + 8.89)
        u_ref = f"U{ch + 1}"
        parts.append(sym("Power_Management:eFuse_Smart", u_ref, f"TPS25940_CH{ch}", "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", 218.44, y_ch, 0, 6, (0, -8.89), (0, 11.43)))

        # Wire IN from trunk (193.04, y_ch - 2.54) to (208.28, y_ch - 2.54)
        parts.append(wire(193.04, y_ch - 2.54, 208.28, y_ch - 2.54))
        if ch < 4:
            parts.append(junc(193.04, y_ch - 2.54))

        # Wire EN and FLT with labels
        parts.append(wire(208.28, y_ch, 198.12, y_ch))
        parts.append(lbl(f"EN{ch}", 198.12, y_ch))
        parts.append(wire(208.28, y_ch + 2.54, 198.12, y_ch + 2.54))
        parts.append(lbl(f"FLT{ch}", 198.12, y_ch + 2.54))

        # Wire GND of eFuse
        parts.append(wire(218.44, y_ch + 8.89, 218.44, y_ch + 13.97))
        parts.append(sym("power:GND", f"#PWR{ch+2:02d}", "GND", "", 218.44, y_ch + 13.97, 0, 1))

        # ILIM resistor R_LIM (R(ch+5)) at (236.22, y_ch + 8.89)
        # Wait: Pin 5 ILIM is at (228.60, y_ch + 2.54). Wire right to (236.22, y_ch + 2.54), down to R pin 1 at (236.22, y_ch + 5.08)
        r_lim = f"R{ch + 5}"
        parts.append(sym("Device:R", r_lim, "10k_ILIM", "Resistor_SMD:R_0603_1608Metric", 236.22, y_ch + 8.89, 0, 2, (2.54, 0), (2.54, 2.54)))
        parts.append(wire(228.60, y_ch + 2.54, 236.22, y_ch + 2.54))
        parts.append(wire(236.22, y_ch + 2.54, 236.22, y_ch + 5.08))
        parts.append(wire(236.22, y_ch + 12.70, 236.22, y_ch + 15.24))
        parts.append(sym("power:GND", f"#PWR{ch+10:02d}", "GND", "", 236.22, y_ch + 15.24, 0, 1))

        # Output rail wire from eFuse OUT (228.60, y_ch - 2.54) right to J(ch+1) Pin 1 (292.10 - 5.08 = 287.02, y_ch - 2.54)
        parts.append(wire(228.60, y_ch - 2.54, 287.02, y_ch - 2.54))
        parts.append(lbl(f"VOUT_CH{ch}", 243.84, y_ch - 2.54))

        # Output filter cap C(ch+3) at (254.00, y_ch + 6.35): Pin 1 at (254.00, y_ch + 2.54) -> up to y_ch - 2.54
        c_out = f"C{ch + 3}"
        parts.append(sym("Device:C", c_out, "10uF_50V", "Capacitor_SMD:C_0805_2012Metric", 254.00, y_ch + 6.35, 0, 2, (2.54, -1.27), (2.54, 1.27)))
        parts.append(wire(254.00, y_ch + 2.54, 254.00, y_ch - 2.54))
        parts.append(junc(254.00, y_ch - 2.54))
        parts.append(wire(254.00, y_ch + 10.16, 254.00, y_ch + 13.97))
        parts.append(sym("power:GND", f"#PWR{ch+20:02d}", "GND", "", 254.00, y_ch + 13.97, 0, 1))

        # Channel Status LED: R(ch+1) at (271.78, y_ch + 3.81) + D(ch+2) at (271.78, y_ch + 13.97)
        r_led = f"R{ch + 1}"
        d_led = f"D{ch + 2}"
        parts.append(sym("Device:R", r_led, "2.2k", "Resistor_SMD:R_0603_1608Metric", 271.78, y_ch + 3.81, 0, 2, (2.54, -1.27), (2.54, 1.27)))
        parts.append(wire(271.78, y_ch, 271.78, y_ch - 2.54))
        parts.append(junc(271.78, y_ch - 2.54))
        parts.append(sym("Device:LED", d_led, f"CH{ch}_OK", "LED_SMD:LED_0603_1608Metric", 271.78, y_ch + 13.97, 90, 2, (2.54, -1.27), (2.54, 1.27)))
        parts.append(wire(271.78, y_ch + 7.62, 271.78, y_ch + 10.16))
        parts.append(wire(271.78, y_ch + 17.78, 271.78, y_ch + 20.32))
        parts.append(sym("power:GND", f"#PWR{ch+30:02d}", "GND", "", 271.78, y_ch + 20.32, 0, 1))

        # Output Screw Terminal J(ch+1) at (292.10, y_ch): Pin 1 (+) at (287.02, y_ch - 2.54), Pin 2 (-) at (287.02, y_ch + 2.54)
        j_out = f"J{ch + 1}"
        parts.append(sym("Connector:Screw_Terminal_01x02", j_out, f"OUT_CH{ch}", "TerminalBlock_Phoenix:MKDS_1x02_P5.08mm", 292.10, y_ch, 0, 2, (0, -6.35), (0, 6.35)))
        parts.append(wire(287.02, y_ch + 2.54, 281.94, y_ch + 2.54))
        parts.append(wire(281.94, y_ch + 2.54, 281.94, y_ch + 7.62))
        parts.append(sym("power:GND", f"#PWR{ch+40:02d}", "GND", "", 281.94, y_ch + 7.62, 0, 1))

    parts.append('  (sheet_instances\n    (path "/"\n      (page "1")\n    )\n  )')
    parts.append(")")

    with open(os.path.join(OUT_DIR, "smart_dc_pdu.kicad_sch"), "w") as f:
        f.write("\n".join(parts))


# ---------------------------------------------------------------------------
# PCB GENERATOR
# Clean, symmetric 100mm x 80mm 2-layer board: (100, 50) to (200, 130)
# ---------------------------------------------------------------------------

def fp_2pad(ref, val, x, y, rot=0, w=1.0, h=1.2, pitch=2.0, n1=(1, "VIN_RAW"), n2=(2, "GND"), model3d="Resistor_SMD.3dshapes/R_0603_1608Metric.wrl"):
    bx = pitch / 2 + w / 2 + 0.35
    by = h / 2 + 0.35
    fx = pitch / 2 + 0.15
    fy = h / 2
    return f"""
  (footprint "Custom:SMD_2Pad" (layer "F.Cu")
    (at {x} {y} {rot})
    (fp_text reference "{ref}" (at 0 {-by - 0.9}) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_text value "{val}" (at 0 {by + 0.9}) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_rect (start {-bx:.2f} {-by:.2f}) (end {bx:.2f} {by:.2f}) (width 0.12) (fill none) (layer "F.SilkS") (tstamp "{uid()}"))
    (fp_rect (start {-fx:.2f} {-fy:.2f}) (end {fx:.2f} {fy:.2f}) (width 0.10) (fill none) (layer "F.Fab") (tstamp "{uid()}"))
    (fp_rect (start {-bx - 0.25:.2f} {-by - 0.25:.2f}) (end {bx + 0.25:.2f} {by + 0.25:.2f}) (width 0.05) (fill none) (layer "F.CrtYd") (tstamp "{uid()}"))
    (fp_circle (center {-bx - 0.3:.2f} 0) (end {-bx - 0.1:.2f} 0) (width 0.15) (fill solid) (layer "F.SilkS") (tstamp "{uid()}"))
    (pad "1" smd rect (at {-pitch/2} 0 {rot}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask") (net {n1[0]} "{n1[1]}") (tstamp "{uid()}"))
    (pad "2" smd rect (at {pitch/2} 0 {rot}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask") (net {n2[0]} "{n2[1]}") (tstamp "{uid()}"))
    (model "${{KICAD10_3DMODEL_DIR}}/{model3d}" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))
  )"""


def fp_sot223(ref, val, x, y, n_in, n_gnd, n_out):
    return f"""
  (footprint "Package_TO_SOT_SMD:SOT-223-3_TabPin2" (layer "F.Cu")
    (at {x} {y})
    (fp_text reference "{ref}" (at 0 -4.8) (layer "F.SilkS") (effects (font (size 1.0 1.0) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_text value "{val}" (at 0 4.8) (layer "F.Fab") (effects (font (size 0.9 0.9) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_rect (start -3.4 -1.9) (end 3.4 1.9) (width 0.12) (fill none) (layer "F.SilkS") (tstamp "{uid()}"))
    (fp_rect (start -3.3 -1.8) (end 3.3 1.8) (width 0.10) (fill none) (layer "F.Fab") (tstamp "{uid()}"))
    (fp_rect (start -3.7 -4.3) (end 3.7 4.3) (width 0.05) (fill none) (layer "F.CrtYd") (tstamp "{uid()}"))
    (pad "1" smd rect (at -2.3 3.1) (size 1.2 1.8) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_in[0]} "{n_in[1]}") (tstamp "{uid()}"))
    (pad "2" smd rect (at 0 3.1) (size 1.2 1.8) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_gnd[0]} "{n_gnd[1]}") (tstamp "{uid()}"))
    (pad "2" smd rect (at 0 -3.1) (size 3.6 1.8) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_gnd[0]} "{n_gnd[1]}") (tstamp "{uid()}"))
    (pad "3" smd rect (at 2.3 3.1) (size 1.2 1.8) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_out[0]} "{n_out[1]}") (tstamp "{uid()}"))
    (model "${{KICAD10_3DMODEL_DIR}}/Package_TO_SOT_SMD.3dshapes/SOT-223.wrl" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 90)))
  )"""


def fp_efuse_soic8(ref, val, x, y, n_in, n_en, n_flt, n_out, n_ilim, n_gnd):
    # Left side (pins 1..3 + GND): IN, EN, FLT, GND; Right side (pins 4..6): OUT, ILIM
    return f"""
  (footprint "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm" (layer "F.Cu")
    (at {x} {y})
    (fp_text reference "{ref}" (at 0 -3.6) (layer "F.SilkS") (effects (font (size 1.0 1.0) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_text value "{val}" (at 0 3.6) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_rect (start -2.0 -2.6) (end 2.0 2.6) (width 0.12) (fill none) (layer "F.SilkS") (tstamp "{uid()}"))
    (pad "1" smd rect (at -2.7 -1.905) (size 1.5 0.65) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_in[0]} "{n_in[1]}") (tstamp "{uid()}"))
    (pad "2" smd rect (at -2.7 -0.635) (size 1.5 0.65) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_en[0]} "{n_en[1]}") (tstamp "{uid()}"))
    (pad "3" smd rect (at -2.7 0.635) (size 1.5 0.65) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_flt[0]} "{n_flt[1]}") (tstamp "{uid()}"))
    (pad "6" smd rect (at -2.7 1.905) (size 1.5 0.65) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_gnd[0]} "{n_gnd[1]}") (tstamp "{uid()}"))
    (pad "4" smd rect (at 2.7 -1.905) (size 1.5 1.8) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_out[0]} "{n_out[1]}") (tstamp "{uid()}"))
    (pad "5" smd rect (at 2.7 1.27) (size 1.5 0.65) (layers "F.Cu" "F.Paste" "F.Mask") (net {n_ilim[0]} "{n_ilim[1]}") (tstamp "{uid()}"))
    (model "${{KICAD10_3DMODEL_DIR}}/Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.wrl" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))
  )"""


def fp_terminal_2pin(ref, val, x, y, rot, n1, n2):
    # Vertical terminal block along edge when rot=90: pad 1 at (0, -2.54), pad 2 at (0, +2.54)
    return f"""
  (footprint "TerminalBlock_Phoenix:MKDS_1x02_P5.08mm" (layer "F.Cu")
    (at {x} {y} {rot})
    (fp_text reference "{ref}" (at 0 -4.8) (layer "F.SilkS") (effects (font (size 1.1 1.1) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_text value "{val}" (at 0 4.8) (layer "F.Fab") (effects (font (size 0.9 0.9) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_rect (start -3.8 -3.2) (end 8.88 3.2) (width 0.15) (fill none) (layer "F.SilkS") (tstamp "{uid()}"))
    (pad "1" thru_hole rect (at 0 0 {rot}) (size 2.8 2.8) (drill 1.3) (layers "*.Cu" "*.Mask") (net {n1[0]} "{n1[1]}") (tstamp "{uid()}"))
    (pad "2" thru_hole circle (at 5.08 0 {rot}) (size 2.8 2.8) (drill 1.3) (layers "*.Cu" "*.Mask") (net {n2[0]} "{n2[1]}") (tstamp "{uid()}"))
    (model "${{KICAD10_3DMODEL_DIR}}/TerminalBlock_Phoenix.3dshapes/TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal.wrl" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))
  )"""


def fp_header_10pin(ref, val, x, y, nets):
    pads = ""
    for i, (nid, nname) in enumerate(nets):
        shape = "rect" if i == 0 else "circle"
        pads += f'\n    (pad "{i+1}" thru_hole {shape} (at 0 {i*2.54}) (size 1.7 1.7) (drill 1.0) (layers "*.Cu" "*.Mask") (net {nid} "{nname}") (tstamp "{uid()}"))'
    return f"""
  (footprint "Connector_PinHeader_2.54mm:PinHeader_1x10" (layer "F.Cu")
    (at {x} {y})
    (fp_text reference "{ref}" (at 0 -2.4) (layer "F.SilkS") (effects (font (size 1.0 1.0) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_text value "{val}" (at 0 25.0) (layer "F.Fab") (effects (font (size 0.9 0.9) (thickness 0.15))) (tstamp "{uid()}"))
    (fp_rect (start -1.27 -1.27) (end 1.27 24.13) (width 0.12) (fill none) (layer "F.SilkS") (tstamp "{uid()}"))
    {pads}
    (model "${{KICAD10_3DMODEL_DIR}}/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x10_P2.54mm_Vertical.wrl" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))
  )"""


def fp_mounting_hole(x, y):
    return f"""
  (footprint "MountingHole:MountingHole_3.2mm_M3" (layer "F.Cu")
    (at {x} {y})
    (pad "" np_thru_hole circle (at 0 0) (size 3.2 3.2) (drill 3.2) (layers "*.Cu" "*.Mask") (tstamp "{uid()}"))
  )"""


def seg(x1, y1, x2, y2, w, net_id, layer="F.Cu"):
    return f'  (segment (start {x1} {y1}) (end {x2} {y2}) (width {w}) (layer "{layer}") (net {net_id}) (tstamp "{uid()}"))'


def via(x, y, net_id):
    return f'  (via (at {x} {y}) (size 0.8) (drill 0.4) (layers "F.Cu" "B.Cu") (net {net_id}) (tstamp "{uid()}"))'


def write_pcb():
    nets = [
        (0, ""),
        (1, "VIN_RAW"),
        (2, "GND"),
        (3, "VIN_PROT"),
        (4, "+3V3"),
        (5, "LED_PWR_A"),
        (6, "EN1"), (7, "FLT1"), (8, "VOUT_CH1"), (9, "ILIM1"), (10, "LED_CH1_A"),
        (11, "EN2"), (12, "FLT2"), (13, "VOUT_CH2"), (14, "ILIM2"), (15, "LED_CH2_A"),
        (16, "EN3"), (17, "FLT3"), (18, "VOUT_CH3"), (19, "ILIM3"), (20, "LED_CH3_A"),
        (21, "EN4"), (22, "FLT4"), (23, "VOUT_CH4"), (24, "ILIM4"), (25, "LED_CH4_A"),
    ]
    nm = {name: nid for nid, name in nets}

    lines = [
        '(kicad_pcb (version 20221018) (generator pcbnew)',
        '  (general (thickness 1.6))',
        '  (paper "A4")',
        '  (layers',
        '    (0 "F.Cu" signal)',
        '    (31 "B.Cu" signal)',
        '    (32 "B.Adhes" user "B.Adhesive")',
        '    (33 "F.Adhes" user "F.Adhesive")',
        '    (34 "B.Paste" user)',
        '    (35 "F.Paste" user)',
        '    (36 "B.SilkS" user "B.Silkscreen")',
        '    (37 "F.SilkS" user "F.Silkscreen")',
        '    (38 "B.Mask" user)',
        '    (39 "F.Mask" user)',
        '    (44 "Edge.Cuts" user)',
        '    (46 "B.CrtYd" user "B.Courtyard")',
        '    (47 "F.CrtYd" user "F.Courtyard")',
        '    (48 "B.Fab" user)',
        '    (49 "F.Fab" user)',
        '  )',
        '  (setup (pad_to_mask_clearance 0.05) (pcbplotparams (layerselection 0x00010fc_ffffffff) (plot_on_all_layers_selection 0x0000000_00000000) (disableapertmacros false) (usegerberextensions false) (usegerberattributes true) (usegerberadvancedattributes true) (creategerberjobfile true) (dashed_line_dash_ratio 12.000000) (dashed_line_gap_ratio 3.000000) (svgprecision 4) (plotframeref false) (viasonmask false) (mode 1) (useauxorigin false) (hpglpennumber 1) (hpglpenspeed 20) (hpglpendiameter 15.000000) (dxfpolygonmode true) (dxfimperialmode true) (dxfusepcbnewfont true) (psnegative false) (psa4output false) (plotreference true) (plotvalue true) (plotinvisibletext false) (sketchpadsonfab false) (subtractmaskfromsilk false) (outputformat 1) (mirror false) (drillshape 1) (scaleselection 1) (outputdirectory "")))',
    ]

    for nid, nname in nets:
        lines.append(f'  (net {nid} "{nname}")')

    # Clean 100mm x 80mm Board Outline: (100, 50) to (200, 130)
    lines.append(f'  (gr_rect (start 100 50) (end 200 130) (width 0.15) (fill none) (layer "Edge.Cuts") (tstamp "{uid()}"))')
    lines.append(f'  (gr_text "SMART DC PDU v2.0 (12-24V 4-CH eFUSE)" (at 150 53.5) (layer "F.SilkS") (effects (font (size 1.6 1.6) (thickness 0.3))) (tstamp "{uid()}"))')
    lines.append(f'  (gr_text "DC IN" (at 107 60) (layer "F.SilkS") (effects (font (size 1.1 1.1) (thickness 0.2))) (tstamp "{uid()}"))')
    lines.append(f'  (gr_text "CTRL BUS" (at 110 86) (layer "F.SilkS") (effects (font (size 1.1 1.1) (thickness 0.2))) (tstamp "{uid()}"))')

    # 4x M3 Mounting Holes
    for mx, my in [(104.5, 54.5), (195.5, 54.5), (104.5, 125.5), (195.5, 125.5)]:
        lines.append(fp_mounting_hole(mx, my))

    # --- LEFT ZONE: Input & 3.3V Regulator ---
    # J1 (DC_IN) at (107, 65) rot=90 -> Pad 1 (VIN_RAW) at (107, 65), Pad 2 (GND) at (107, 70.08)
    lines.append(fp_terminal_2pin("J1", "DC_IN", 107, 65, 90, (1, "VIN_RAW"), (2, "GND")))
    # Fuse F1 at (117, 65) -> Pad 1 at (114.8, 65), Pad 2 at (119.2, 65)
    lines.append(fp_2pad("F1", "10A", 117, 65, 0, 1.8, 2.6, 4.4, (1, "VIN_RAW"), (3, "VIN_PROT"), "Fuse.3dshapes/Fuse_1812_4532Metric.wrl"))
    lines.append(seg(107, 65, 114.8, 65, 1.5, nm["VIN_RAW"]))

    # TVS D1 at (126, 67) rot=90 -> Pad 1 (VIN_PROT) at (126, 64.9), Pad 2 (GND) at (126, 69.1)
    lines.append(fp_2pad("D1", "SMBJ28A", 126, 67, 90, 1.8, 2.2, 4.2, (3, "VIN_PROT"), (2, "GND"), "Diode_SMD.3dshapes/D_SMB.wrl"))
    # Bulk Cap C1 at (133, 67) rot=90 -> Pad 1 at (133, 64.75), Pad 2 at (133, 69.25)
    lines.append(fp_2pad("C1", "100uF", 133, 67, 90, 2.0, 2.5, 4.5, (3, "VIN_PROT"), (2, "GND"), "Capacitor_SMD.3dshapes/CP_Elec_8x10.wrl"))
    # Decoupling C2 at (139, 67) rot=90 -> Pad 1 at (139, 66), Pad 2 at (139, 68)
    lines.append(fp_2pad("C2", "100nF", 139, 67, 90, 1.0, 1.2, 2.0, (3, "VIN_PROT"), (2, "GND"), "Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl"))

    # Route VIN_PROT top bus from F1 (119.2, 65) to D1, C1, C2 and vertical trunk at x=145
    lines.append(seg(119.2, 65, 126, 65, 1.2, nm["VIN_PROT"]))
    lines.append(seg(126, 64.9, 133, 64.75, 1.2, nm["VIN_PROT"]))
    lines.append(seg(133, 64.75, 139, 66, 1.2, nm["VIN_PROT"]))
    lines.append(seg(139, 66, 145, 66, 1.2, nm["VIN_PROT"]))

    # 3.3V LDO U1 at (126, 78): VI at (123.7, 81.1), GND at (126, 81.1), VO at (128.3, 81.1)
    lines.append(fp_sot223("U1", "LM2936-3.3", 126, 78, (3, "VIN_PROT"), (2, "GND"), (4, "+3V3")))
    lines.append(seg(126, 64.9, 123.7, 64.9, 0.5, nm["VIN_PROT"]))
    lines.append(seg(123.7, 64.9, 123.7, 81.1, 0.5, nm["VIN_PROT"]))

    # C3 (1uF) on +3V3 at (134, 81.1)
    lines.append(fp_2pad("C3", "1uF", 134, 81.1, 90, 1.0, 1.2, 2.0, (4, "+3V3"), (2, "GND"), "Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl"))
    lines.append(seg(128.3, 81.1, 134, 80.1, 0.4, nm["+3V3"]))

    # Power LED R1 + D2 at (139, 77) & (139, 82)
    lines.append(fp_2pad("R1", "1k", 139, 77, 90, 0.8, 0.9, 1.6, (4, "+3V3"), (5, "LED_PWR_A")))
    lines.append(fp_2pad("D2", "PWR", 139, 82, 90, 0.8, 0.9, 1.6, (5, "LED_PWR_A"), (2, "GND"), "LED_SMD.3dshapes/LED_0603_1608Metric.wrl"))
    lines.append(seg(134, 80.1, 134, 76.2, 0.3, nm["+3V3"]))
    lines.append(seg(134, 76.2, 139, 76.2, 0.3, nm["+3V3"]))
    lines.append(seg(139, 77.8, 139, 81.2, 0.25, nm["LED_PWR_A"]))

    # Controller Bus Header J6 at (110, 91)
    ctrl_pins = [
        (4, "+3V3"),
        (6, "EN1"), (7, "FLT1"),
        (11, "EN2"), (12, "FLT2"),
        (16, "EN3"), (17, "FLT3"),
        (21, "EN4"), (22, "FLT4"),
        (2, "GND"),
    ]
    lines.append(fp_header_10pin("J6", "CTRL_BUS", 110, 91, ctrl_pins))
    # Route +3V3 from U1 (128.3, 81.1) to J6 pin 1 (110, 91)
    lines.append(seg(128.3, 81.1, 128.3, 88, 0.3, nm["+3V3"]))
    lines.append(seg(128.3, 88, 110, 88, 0.3, nm["+3V3"]))
    lines.append(seg(110, 88, 110, 91, 0.3, nm["+3V3"]))

    # --- CENTER-TO-RIGHT ZONE: 4 Neat Horizontal Rows for CH1..CH4 ---
    # Trunk VIN_PROT at x=145 from y=62 down to y=114
    lines.append(seg(145, 62, 145, 114, 1.2, nm["VIN_PROT"]))

    for idx in range(4):
        ch = idx + 1
        y_ch = 64.0 + idx * 16.5  # 64.0, 80.5, 97.0, 113.5

        n_in = (3, "VIN_PROT")
        n_en = (nm[f"EN{ch}"], f"EN{ch}")
        n_flt = (nm[f"FLT{ch}"], f"FLT{ch}")
        n_out = (nm[f"VOUT_CH{ch}"], f"VOUT_CH{ch}")
        n_ilim = (nm[f"ILIM{ch}"], f"ILIM{ch}")
        n_led = (nm[f"LED_CH{ch}_A"], f"LED_CH{ch}_A")
        n_gnd = (2, "GND")

        # Smart eFuse IC U(ch+1) at x=153, y=y_ch
        lines.append(fp_efuse_soic8(f"U{ch+1}", "TPS25940", 153, y_ch, n_in, n_en, n_flt, n_out, n_ilim, n_gnd))
        # Connect VIN_PROT trunk (x=145) to U(ch+1) pin 1 (150.3, y_ch - 1.905)
        lines.append(seg(145, y_ch - 1.905, 150.3, y_ch - 1.905, 1.0, nm["VIN_PROT"]))

        # ILIM resistor R(ch+5) at (162, y_ch + 3.5) rot=0
        lines.append(fp_2pad(f"R{ch+5}", "10k", 162, y_ch + 3.5, 0, 0.8, 0.9, 1.6, n_ilim, n_gnd))
        lines.append(seg(155.7, y_ch + 1.27, 161.2, y_ch + 1.27, 0.25, n_ilim[0]))
        lines.append(seg(161.2, y_ch + 1.27, 161.2, y_ch + 3.5, 0.25, n_ilim[0]))

        # Output Cap C(ch+3) at (169, y_ch - 1.9) rot=90
        lines.append(fp_2pad(f"C{ch+3}", "10uF", 169, y_ch - 1.9, 90, 1.0, 1.2, 2.0, n_out, n_gnd, "Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl"))
        # Status Resistor R(ch+1) at (176, y_ch - 1.9) rot=90
        lines.append(fp_2pad(f"R{ch+1}", "2.2k", 176, y_ch - 1.9, 90, 0.8, 0.9, 1.6, n_out, n_led))
        # Status LED D(ch+2) at (181, y_ch - 1.9) rot=90
        lines.append(fp_2pad(f"D{ch+2}", f"CH{ch}", 181, y_ch - 1.9, 90, 0.8, 0.9, 1.6, n_led, n_gnd, "LED_SMD.3dshapes/LED_0603_1608Metric.wrl"))

        # Output Terminal J(ch+1) at (191, y_ch - 2.5) rot=90 -> Pad 1 at (191, y_ch - 2.5), Pad 2 GND at (191, y_ch + 2.58)
        lines.append(fp_terminal_2pin(f"J{ch+1}", f"CH{ch}", 191, y_ch - 2.5, 90, n_out, n_gnd))
        lines.append(f'  (gr_text "CH{ch}" (at 185.5 {y_ch - 5.5}) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))) (tstamp "{uid()}"))')

        # Route VOUT_CHx cleanly from U(ch+1) pin 4 (155.7, y_ch - 1.905) -> C(ch+3) -> R(ch+1) -> J(ch+1)
        lines.append(seg(155.7, y_ch - 1.905, 169, y_ch - 2.9, 1.2, n_out[0]))
        lines.append(seg(169, y_ch - 2.9, 176, y_ch - 2.7, 1.2, n_out[0]))
        lines.append(seg(176, y_ch - 2.7, 191, y_ch - 2.5, 1.2, n_out[0]))
        # Route LED_CHx_A from R(ch+1) pad 2 (176, y_ch - 1.1) to D(ch+2) pad 1 (181, y_ch - 2.7)
        lines.append(seg(176, y_ch - 1.1, 181, y_ch - 1.1, 0.25, n_led[0]))
        lines.append(seg(181, y_ch - 1.1, 181, y_ch - 2.7, 0.25, n_led[0]))

        # Route ENx and FLTx from J6 to U(ch+1) cleanly on B.Cu with vias!
        j6_en_y = 91 + (1 + idx * 2) * 2.54
        j6_flt_y = 91 + (2 + idx * 2) * 2.54
        bus_x_en = 118 + idx * 2.5
        bus_x_flt = 119.2 + idx * 2.5
        # J6 -> via -> B.Cu -> via near U(ch+1)
        lines.append(seg(110, j6_en_y, bus_x_en, j6_en_y, 0.25, n_en[0], "F.Cu"))
        lines.append(via(bus_x_en, j6_en_y, n_en[0]))
        lines.append(seg(bus_x_en, j6_en_y, bus_x_en, y_ch - 0.635, 0.25, n_en[0], "B.Cu"))
        lines.append(seg(bus_x_en, y_ch - 0.635, 148, y_ch - 0.635, 0.25, n_en[0], "B.Cu"))
        lines.append(via(148, y_ch - 0.635, n_en[0]))
        lines.append(seg(148, y_ch - 0.635, 150.3, y_ch - 0.635, 0.25, n_en[0], "F.Cu"))

        lines.append(seg(110, j6_flt_y, bus_x_flt, j6_flt_y, 0.25, n_flt[0], "F.Cu"))
        lines.append(via(bus_x_flt, j6_flt_y, n_flt[0]))
        lines.append(seg(bus_x_flt, j6_flt_y, bus_x_flt, y_ch + 0.635, 0.25, n_flt[0], "B.Cu"))
        lines.append(seg(bus_x_flt, y_ch + 0.635, 148, y_ch + 0.635, 0.25, n_flt[0], "B.Cu"))
        lines.append(via(148, y_ch + 0.635, n_flt[0]))
        lines.append(seg(148, y_ch + 0.635, 150.3, y_ch + 0.635, 0.25, n_flt[0], "F.Cu"))

        # Add GND vias for SMD pads on F.Cu
        for gx, gy in [(150.3, y_ch + 3.5), (162.8, y_ch + 5.0), (169, y_ch + 0.5), (181, y_ch + 0.5)]:
            lines.append(via(gx, gy, 2))

    # GND vias for left-side SMD pads
    for gx, gy in [(126, 71), (133, 71), (139, 70), (126, 83), (134, 83.5), (139, 84.5)]:
        lines.append(via(gx, gy, 2))

    # GND copper pour on B.Cu
    lines.append(f"""
  (zone (net 2) (net_name "GND") (layer "B.Cu") (tstamp "{uid()}")
    (hatch edge 0.508)
    (connect_pads (clearance 0.3))
    (min_thickness 0.25)
    (fill yes (thermal_gap 0.508) (thermal_bridge_width 0.508))
    (polygon
      (pts
        (xy 101 51) (xy 199 51) (xy 199 129) (xy 101 129)
      )
    )
  )""")

    lines.append(")")
    with open(os.path.join(OUT_DIR, "smart_dc_pdu.kicad_pcb"), "w") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    write_pro()
    write_sch()
    write_pcb()
    print("Generated v2.0 smart_dc_pdu KiCad project successfully.")
