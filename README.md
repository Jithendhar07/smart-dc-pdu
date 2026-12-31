# Engineering Design Report: Intelligent DC Power Distribution & Fault Protection PCB

**Project Name:** `smart_dc_pdu` (Revision 2.0)  
**Target CAD Tool:** KiCad 7.0+ / KiCad 10.0.9  
**Board Form Factor:** 100 mm × 80 mm, 2-Layer FR-4 (`1.6 mm` thickness)  
**Repository:** [Jithendhar07/smart-dc-pdu](https://github.com/Jithendhar07/smart-dc-pdu)

---

## 1. Executive Summary

The **Intelligent DC Power Distribution & Fault Protection PCB** is a 4-channel smart power distribution unit (PDU) designed to safely distribute a **12 V–24 V DC** main power rail to four independent loads. Instead of relying solely on slow, single-use mechanical fuses, each output channel is protected by a dedicated **smart eFuse IC** with programmable current limiting, fast short-circuit/over-temperature shutdown, per-channel enable/disable control (`EN1`–`EN4`), and real-time fault reporting (`FLT1`–`FLT4`) to an external microcontroller.

---

## 2. Step-by-Step Design Methodology

### Step 1: System Architecture & Functional Partitioning
To keep the circuit modular, safe, and easy to troubleshoot, the design was partitioned into four distinct functional blocks:
1. **Input Surge & Overcurrent Protection:** Protects the board and upstream power supply from overcurrent, voltage spikes, and switching transients.
2. **3.3 V Regulated Logic Supply:** Steps down the protected DC bus to `+3V3` to power an external controller (MCU) and status indicators.
3. **Intelligent Controller Bus (`CTRL_BUS`):** Exposes `+3V3`, `GND`, four enable inputs (`EN1`–`EN4`), and four fault outputs (`FLT1`–`FLT4`) on a standard 2.54 mm header.
4. **4-Channel Smart eFuse Distribution:** Four identical, isolated output channels (`CH1`–`CH4`), each with its own eFuse, current-limit resistor, output filter capacitor, status LED, and screw terminal.

### Step 2: Schematic Capture & Net Connectivity
The schematic ([smart_dc_pdu.kicad_sch](./smart_dc_pdu.kicad_sch)) was created on an A3 sheet with clear left-to-right signal and power flow:
- **Power Rails:** `J1` (`DC_IN_12-24V`) feeds `VIN_RAW` through `F1` (`10A_FUSE`) onto the main `VIN_PROT` bus. `PWR_FLAG` symbols are placed on `VIN_RAW` and `GND` for clean electrical rules checking.
- **Transient Suppression & Filtering:** `D1` (`SMBJ28A` TVS diode), `C1` (`100 µF`), and `C2` (`100 nF`) are wired in parallel across `VIN_PROT` and `GND` with explicit junction dots.
- **Logic Rail:** `U1` (`LM2936-3.3`) regulates `VIN_PROT` down to `+3V3`, decoupled by `C3` (`1 µF`) and indicated by `D2` (`PWR_GREEN`) via `R1` (`1 kΩ`).
- **Physical `CTRL_BUS` Wiring:** `J6` (`CTRL_BUS`, 10-pin header) is wired directly with orthogonal bus lines to `EN` and `FLT` pins on `U2`–`U5`.
- **Output Channels (`CH1`–`CH4`):** Each eFuse (`U2`–`U5`) connects its `ILIM` pin to `GND` via a `10 kΩ` resistor (`R6`–`R9`), and drives `VOUT_CH1`–`VOUT_CH4` through output capacitors (`C4`–`C7`, `10 µF`) and status LEDs (`D3`–`D6` via `R2`–`R5`, `2.2 kΩ`) to output screw terminals (`J2`–`J5`).

### Step 3: PCB Layout, Placement & Routing
The 2-layer PCB ([smart_dc_pdu.kicad_pcb](./smart_dc_pdu.kicad_pcb)) was laid out on a **100 mm × 80 mm** outline (`Edge.Cuts`) with **4× M3 mounting holes** at the corners:
- **Left-to-Right Power Flow:**
  - **Left Edge:** `J1` (DC Input), `F1` (Input Fuse), `D1` (TVS), `C1`/`C2` (Input Capacitors), `U1` (3.3 V LDO), and `J6` (`CTRL_BUS` header).
  - **Center-to-Right:** Four symmetric horizontal rows (`CH1`–`CH4`, spaced `16.5 mm` apart vertically) containing `U2`–`U5` (eFuses), `R6`–`R9` (`ILIM`), `C4`–`C7` (output caps), `R2`–`R5` & `D3`–`D6` (LEDs), and `J2`–`J5` (output terminals aligned along the right edge).
- **Trace Widths & Layer Stackup:**
  - `VIN_RAW`: **1.5 mm** wide trace on `F.Cu` for main input current.
  - `VIN_PROT` & `VOUT_CH1`–`VOUT_CH4`: **1.2 mm** wide power buses on `F.Cu`.
  - `+3V3` & `LED` signals: **0.25 mm – 0.4 mm** traces on `F.Cu`.
  - `EN1`–`EN4` & `FLT1`–`FLT4`: **0.25 mm** traces routed cleanly on `B.Cu` using `0.8 mm` / `0.4 mm` vias to avoid crossing high-current `F.Cu` buses.
  - **Ground Plane:** Full `GND` copper pour on `B.Cu` with thermal reliefs and dedicated `GND` stitching vias near SMD pads.

### Step 4: Silkscreen, Courtyards & KiCad 10 3D Models
Every footprint on the PCB includes:
- **`F.SilkS`:** Component body outlines, reference designators (`J1`, `U1`–`U5`, `R1`–`R9`, etc.), pin-1 polarity markers, and board title/channel labels (`CH1`–`CH4`, `DC IN`, `CTRL BUS`).
- **`F.Fab` & `F.CrtYd`:** Fabrication outlines and courtyard keep-out boundaries.
- **3D Models:** All 34 footprints reference KiCad 10's native 3D model library (`${KICAD10_3DMODEL_DIR}/...`) so the board renders completely in KiCad 10.0.9's 3D Viewer (`Alt+3`).

### Step 5: Manufacturing Exports & Version Control
Using `kicad-cli`, the following manufacturing and documentation files were generated and committed to GitHub:
- **Gerbers & Drill Files (`/fab/`):** `F.Cu`, `B.Cu`, `F.Mask`, `B.Mask`, `F.Paste`, `B.Paste`, `F.SilkS`, `B.SilkS`, `Edge.Cuts`, `F.Fab`, `B.Fab`, `F.Courtyard`, `B.Courtyard`, `smart_dc_pdu-job.gbrjob`, and Excellon drill file `smart_dc_pdu.drl`.
- **Visual Renders (`/renders/`):** `schematic.pdf`, `pcb_top.svg`, and `pcb_all.svg`.

---

## 3. Complete Bill of Materials (BOM) & Footprints

| Ref | Qty | Value / Part | Role in Circuit | PCB Footprint | 3D Model (`${KICAD10_3DMODEL_DIR}/...`) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`J1`** | 1 | `DC_IN_12-24V` | Main DC power input terminal | `TerminalBlock_Phoenix:MKDS_1x02_P5.08mm` | `TerminalBlock_Phoenix.3dshapes/TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal.wrl` |
| **`J2`–`J5`** | 4 | `OUT_CH1`–`OUT_CH4` | Protected DC output terminals | `TerminalBlock_Phoenix:MKDS_1x02_P5.08mm` | `TerminalBlock_Phoenix.3dshapes/TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal.wrl` |
| **`J6`** | 1 | `CTRL_BUS` (1×10) | `+3V3`, `GND`, `EN1`–`EN4`, `FLT1`–`FLT4` header | `Connector_PinHeader_2.54mm:PinHeader_1x10` | `Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x10_P2.54mm_Vertical.wrl` |
| **`F1`** | 1 | `10A_FUSE` | Main input overcurrent fuse | `Fuse:Fuse_1812_4532Metric` (SMD 1812) | `Fuse.3dshapes/Fuse_1812_4532Metric.wrl` |
| **`D1`** | 1 | `SMBJ28A` | Input TVS surge/transient clamp | `Diode_SMD:D_SMB` (SMB) | `Diode_SMD.3dshapes/D_SMB.wrl` |
| **`U1`** | 1 | `LM2936-3.3` | 3.3 V LDO logic voltage regulator | `Package_TO_SOT_SMD:SOT-223-3_TabPin2` | `Package_TO_SOT_SMD.3dshapes/SOT-223.wrl` |
| **`U2`–`U5`** | 4 | `TPS25940` | Smart eFuse (current limit & fault detect) | `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | `Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.wrl` |
| **`C1`** | 1 | `100uF_50V` | Bulk input energy storage capacitor | `Capacitor_SMD:CP_Elec_8x10` | `Capacitor_SMD.3dshapes/CP_Elec_8x10.wrl` |
| **`C2`** | 1 | `100nF_50V` | High-frequency input decoupling | `Capacitor_SMD:C_0805_2012Metric` | `Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl` |
| **`C3`** | 1 | `1uF_16V` | 3.3 V LDO output stability capacitor | `Capacitor_SMD:C_0805_2012Metric` | `Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl` |
| **`C4`–`C7`** | 4 | `10uF_50V` | Per-channel output filter capacitors | `Capacitor_SMD:C_0805_2012Metric` | `Capacitor_SMD.3dshapes/C_0805_2012Metric.wrl` |
| **`R1`** | 1 | `1k` | `+3V3` power LED current-limiting resistor | `Resistor_SMD:R_0603_1608Metric` | `Resistor_SMD.3dshapes/R_0603_1608Metric.wrl` |
| **`R2`–`R5`** | 4 | `2.2k` | Channel status LED resistors | `Resistor_SMD:R_0603_1608Metric` | `Resistor_SMD.3dshapes/R_0603_1608Metric.wrl` |
| **`R6`–`R9`** | 4 | `10k_ILIM` | Per-channel eFuse current-limit programming | `Resistor_SMD:R_0603_1608Metric` | `Resistor_SMD.3dshapes/R_0603_1608Metric.wrl` |
| **`D2`** | 1 | `PWR_GREEN` | 3.3 V logic power indicator LED | `LED_SMD:LED_0603_1608Metric` | `LED_SMD.3dshapes/LED_0603_1608Metric.wrl` |
| **`D3`–`D6`** | 4 | `CH1_OK`–`CH4_OK` | Per-channel output active LEDs | `LED_SMD:LED_0603_1608Metric` | `LED_SMD.3dshapes/LED_0603_1608Metric.wrl` |
| **Mech** | 4 | `M3 Mounting` | Corner mechanical mounting holes (`3.2 mm`) | `MountingHole:MountingHole_3.2mm_M3` | — |

---

## 4. Pre-Fabrication Engineering Checklist

Before ordering PCBs from a manufacturer (JLCPCB, PCBWay, etc.), verify these four items in **KiCad 10.0.9**:
1. **Voltage Rating vs. eFuse IC:** `TPS25940` is rated up to **18 V** (ideal for 12 V systems). For **24 V** operation, substitute a 24 V+ eFuse such as `TPS25982` or `TPS1663`.
2. **Exact Package/Pinout Match:** Verify the `U2`–`U5` footprint against the exact IC package you purchase (`TPS25940` is typically WSON-10 rather than SOIC-8).
3. **Open-Drain `FLT` Pull-Ups:** Ensure your external MCU enables internal pull-ups on `FLT1`–`FLT4`, or add external `10 kΩ` pull-up resistors to `+3V3`.
4. **Zone Refill & DRC:** Inside KiCad's PCB Editor, press **`B`** to refill the `GND` copper pour and run **Inspect → Design Rules Checker (DRC)** and **Electrical Rules Checker (ERC)** with zero errors.
