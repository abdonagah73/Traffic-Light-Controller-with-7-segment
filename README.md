# Traffic Light Controller with 7-Segment Countdown (`4 → 0`)

![Course](https://img.shields.io/badge/Course-Electrical%20Engineering-003757?style=for-the-badge)
![University](https://img.shields.io/badge/University-Helwan%20National%20University%20(HNU)-45B0E1?style=for-the-badge)
![Simulation](https://img.shields.io/badge/Simulation-Proteus%20ISIS-16A34A?style=for-the-badge)
![ICs](https://img.shields.io/badge/ICs-NE555%20%7C%20CD4017%20%7C%2074192%20%7C%207447-1E293B?style=for-the-badge)
![Supply](https://img.shields.io/badge/Power%20Supply-%2B5V%20DC-B45309?style=for-the-badge)

A discrete digital electronics project implementing a repeating **Traffic Light Controller** synchronized with a **7-Segment Countdown Display (`4 → 3 → 2 → 1 → 0`)** without a microcontroller, designed and verified in **Proteus ISIS**.

---

## Repository Contents

| File | Type | Description |
| :--- | :---: | :--- |
| [Traffic_Light_Controller_with_7_Segment_Report.pdf](Traffic_Light_Controller_with_7_Segment_Report.pdf) | `PDF` | Complete 12-page university project report (architecture, math, BOM, timing, simulation, and hardware guide) |
| [Traffic Light Controller with 7 segment.pdf](Traffic%20Light%20Controller%20with%207%20segment.pdf) | `PDF` | Official vector schematic exported from Proteus ISIS |
| [Protues Traffic Light Controller with 7 segment.rar](Protues%20Traffic%20Light%20Controller%20with%207%20segment.rar) | `RAR` | Proteus ISIS project archive (`.pdsprj`) ready to open and simulate |
| [Traffic Light Controller with 7 segment.png](Traffic%20Light%20Controller%20with%207%20segment.png) | `PNG` | Live Proteus simulation snapshot (`Q5` active → Green LED `D7` ON, display showing `3`) |
| [Circuit_Schematic_Clean.png](Circuit_Schematic_Clean.png) | `PNG` | High-resolution clean white-background circuit schematic |

---

## Circuit Visuals

### Clean Circuit Schematic
![Clean Circuit Schematic](Circuit_Schematic_Clean.png)

### Live Proteus Simulation Snapshot
![Proteus Live Simulation](Traffic%20Light%20Controller%20with%207%20segment.png)

---

## System Overview & Architecture

The circuit operates on a regulated **`+5V DC`** supply and divides into three functional blocks sharing a single clock line:

1. **Clock Generator (`U2: NE555` Astable Multivibrator):**
   - Timing components: `R5 = 10 kΩ`, `R4 = 1 kΩ`, `C4 = 100 µF`, control bypass `C3 = 10 nF`, and supply decoupling `C1 = C2 = 100 nF`.
   - Output period and frequency:
     - $T_{\text{HIGH}} \approx 0.693 \times (R_5 + R_4) \times C_4 = 0.762\text{ s}$
     - $T_{\text{LOW}} \approx 0.693 \times R_4 \times C_4 = 0.069\text{ s}$
     - $T \approx 0.832\text{ s} \quad (f \approx 1.20\text{ Hz},\ \text{Duty} \approx 91.7\%)$
   - Routed through an **SPST switch** to pause or run both counters synchronously.

2. **Traffic-Light Sequencer (`U1: CD4017` + `10× 1N4148` Diode-OR Matrix):**
   - `E` (Pin 13) and `MR` (Pin 15) are grounded so `Q0–Q9` step sequentially on every pulse.
   - Ten `1N4148` diodes isolate outputs while steering current to the LEDs through `220 Ω` resistors (`R1–R3`):
     - **`Q0–Q3`** (`D3, D1, D8, D13`) → **Red LED (`D5`)** — 4 pulses (`~3.33 s`)
     - **`Q4–Q7`** (`D4, D11, D12, D2`) → **Green LED (`D7`)** — 4 pulses (`~3.33 s`)
     - **`Q8–Q9`** (`D9, D10`) → **Yellow LED (`D6`)** — 2 pulses (`~1.66 s`)

3. **Countdown Display (`U4: 74192` + `U3: 7447` + Common-Anode 7-Segment):**
   - `U4 (74192)` preset inputs are hardwired to **`0100₂ = 4`** (`D2 = +5V`; `D0, D1, D3 = GND`), with `UP = +5V`, `MR = GND`, and the clock connected to `DN` (Pin 4).
   - `TCD` (Pin 13) is wired back to `PL` (Pin 11) so the counter automatically reloads **`4`** after reaching **`0`**, producing a repeating **`4 → 3 → 2 → 1 → 0`** modulo-5 countdown.
   - `U3 (7447)` converts the 4-bit BCD output (`Q0–Q3`) into active-low segment drives (`QA–QG`) through seven `220 Ω` resistors (`R6–R12`) to a **Common-Anode (`+5V`) 7-Segment Display**.

---

## Bill of Materials (BOM)

| Ref. | Component | Qty | Value / Type | Role |
| :--- | :--- | :---: | :--- | :--- |
| `U2` | NE555 Timer IC | 1 | 8-pin DIP | Astable clock generator (`~1.20 Hz`) |
| `U1` | CD4017 Decade Counter | 1 | 16-pin DIP | 10-state sequential traffic controller |
| `U4` | 74192 Up/Down BCD Counter | 1 | 16-pin DIP | Presettable `4 → 0` down counter (`TCD → PL`) |
| `U3` | 7447 BCD-to-7-Seg Driver | 1 | 16-pin DIP | Active-low 7-segment decoder |
| `D1–D4, D8–D13` | 1N4148 Diodes | 10 | Signal Diode | Diode-OR steering matrix |
| `D5, D7, D6` | Red, Green, Yellow LEDs | 3 | 5 mm LED | Traffic signal indicators |
| `DISP1` | 7-Segment Display | 1 | Common-Anode | Displays countdown digits `4 → 0` |
| `R1–R3, R6–R12` | Current-Limiting Resistors | 10 | `220 Ω` | LED and segment current protection |
| `R5, R4` | Timing Resistors | 2 | `10 kΩ`, `1 kΩ` | NE555 charge/discharge timing |
| `C4` | Timing Capacitor | 1 | `100 µF` | Sets `~0.832 s` clock period |
| `C1, C2, C3` | Decoupling & Control Caps | 3 | `2×100 nF`, `10 nF` | `+5V` rail filtering & Pin 5 noise bypass |

---

## Traffic Phase Timing Summary

| Phase | CD4017 Outputs | Active Diodes | Active LED | Duration (Pulses) | Approx. Time |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Phase 1 — STOP** | `Q0 – Q3` | `D3, D1, D8, D13` | **Red (`D5`)** | 4 pulses | `~3.33 s` |
| **Phase 2 — GO** | `Q4 – Q7` | `D4, D11, D12, D2` | **Green (`D7`)** | 4 pulses | `~3.33 s` |
| **Phase 3 — CAUTION** | `Q8 – Q9` | `D9, D10` | **Yellow (`D6`)** | 2 pulses | `~1.66 s` |
| **Total Cycle** | `Q0 – Q9` | `10 diodes` | — | **10 pulses** | **`~8.32 s`** |

---

## How to Run the Simulation

1. Download and extract **[`Protues Traffic Light Controller with 7 segment.rar`](Protues%20Traffic%20Light%20Controller%20with%207%20segment.rar)**.
2. Open `Traffic Light Controller with 7 segment.pdsprj` in **Proteus ISIS (v8.x or newer)**.
3. Click **Play** (bottom-left simulation bar) and ensure the **SPST Clock Switch** next to `U2` Pin 3 is closed to observe the LED sequence and `4 → 0` 7-segment countdown.

---

## Project Team & Supervision

- **Course:** Electrical Engineering
- **University:** Helwan National University (HNU)
- **Supervised by:** `Dr. [Doctor Name]`

| No. | Student Name | Student Code / ID |
| :---: | :--- | :---: |
| `1` | `[Student 1 Name]` | `[Code / ID 1]` |
| `2` | `[Student 2 Name]` | `[Code / ID 2]` |
| `3` | `[Student 3 Name]` | `[Code / ID 3]` |
| `4` | `[Student 4 Name]` | `[Code / ID 4]` |
| `5` | `[Student 5 Name]` | `[Code / ID 5]` |
