# Traffic Light Controller with 7-Segment Countdown (`2 → 0`)

![Course](https://img.shields.io/badge/Course-Electrical%20Engineering-003757?style=for-the-badge)
![University](https://img.shields.io/badge/University-Helwan%20National%20University%20(HNU)-45B0E1?style=for-the-badge)
![Simulation](https://img.shields.io/badge/Simulation-Proteus%208%20ISIS-16A34A?style=for-the-badge)
![ICs](https://img.shields.io/badge/ICs-NE555%20%7C%20CD4017%20%7C%2074192%20%7C%207447-1E293B?style=for-the-badge)
![Supply](https://img.shields.io/badge/Power%20Supply-%2B5V%20DC%20Regulated-B45309?style=for-the-badge)
![Status](https://img.shields.io/badge/Build-Hardware%20Verified-0F766E?style=for-the-badge)

A discrete digital electronics project implementing a synchronized **Traffic Light Controller** paired with a **7-Segment Countdown Display (`2 → 1 → 0`)** using classic logic ICs — **no microcontroller and no programming required**. Designed and verified in **Proteus ISIS**, then built and tested on a real breadboard.

---

## Repository Contents

| File | Type | Description |
| :--- | :---: | :--- |
| [Traffic-Light-Controller-Report.pdf](Traffic-Light-Controller-Report.pdf) | `PDF` | Complete 11-page university report (team, components, assembly steps, Proteus simulation, hardware build, and challenges) |
| [Proteus-Schematic.pdf](Proteus-Schematic.pdf) | `PDF` | Official 1-page vector circuit schematic exported from Proteus ISIS |
| [Traffic-Light-Controller.pdsprj](Traffic-Light-Controller.pdsprj) | `PDSPRJ` | Ready-to-open Proteus 8.9+ ISIS project file (no archive extraction needed) |
| [Proteus-Schematic.png](Proteus-Schematic.png) | `PNG` | Clean circuit schematic preview image |
| [Hardware-Breadboard.jpeg](Hardware-Breadboard.jpeg) | `JPEG` | Photo of the completed breadboard hardware prototype |
| [Hardware-Demo.mp4](Hardware-Demo.mp4) | `MP4` | 11-second live demo video of the working hardware circuit |

---

## Visual Preview

### Proteus Circuit Schematic
![Proteus Circuit Schematic](Proteus-Schematic.png)

### Breadboard Hardware Prototype
![Breadboard Hardware Build](Hardware-Breadboard.jpeg)

> **Live Demo Video:** [Watch Hardware Demo (`Hardware-Demo.mp4`, 11 s, ~2.3 MB)](Hardware-Demo.mp4) — click to preview or download the working breadboard cycle.

---

## System Overview

The entire circuit runs from a single regulated **`+5V DC`** rail (9V battery stepped down through a +5V breadboard power regulator module, stabilized by `C1` and `C2` `100 nF` decoupling capacitors). One shared **`NE555`** clock pulse drives both the traffic light sequencer and the numeric countdown stage so they remain synchronized.

```mermaid
flowchart LR
    PWR["+5V DC Supply (9V + Regulator + 2x 100nF)"] --> CLK["NE555 Clock Generator (U2, ~1.20 Hz)"]
    CLK --> SW["SPST Switch (Run / Pause)"]
    SW --> SEQ["CD4017 Decade Counter (U1, Q0-Q5, Q6->MR)"]
    SW --> CNT["74192 Down Counter (U4, Preset 2, TCD->PL)"]
    SEQ --> LED["3-LED Traffic Module (Red / Green / Yellow)"]
    CNT --> DEC["7447 BCD Decoder (U3, Active-Low)"]
    DEC --> RES["7x 220 ohm Resistors (R6-R12)"]
    RES --> DSP["Common-Anode 7-Segment (2 -> 1 -> 0)"]
```

### Three Core Blocks
1. **Clock Generator (`NE555` Timer — `U2`):** Configured in astable mode to generate steady repeating pulses through an SPST toggle switch (start/pause).
2. **Traffic-Light Sequencer (`CD4017` — `U1`):** Steps through outputs `Q0–Q5` with `Q6` (Pin 5) wired directly to Master Reset (`MR`, Pin 15) for an automatic 6-state loop: **Red (`Q0–Q1`) → Green (`Q2–Q3`) → Yellow (`Q4–Q5`)**, 2 clock counts per color.
3. **Countdown Display (`74192` + `7447` + Common-Anode 7-Segment):** `U4` (`74192`) is hardwired to preset binary **`0010₂` (`2`)** (`D1 = +5V`, `D0/D2/D3 = GND`) with `TCD` (Pin 13) tied to `PL` (Pin 11) so it automatically reloads `2` after `0`. `U3` (`7447`) drives the **Common-Anode 7-Segment** display through seven `220 Ω` resistors (`R6–R12`) to display **`2 → 1 → 0`**.

---

## Timing Calculations & State Sequence

### NE555 Astable Clock (`R5 = 10 kΩ`, `R4 = 1 kΩ`, `C4 = 100 µF`)

$$t_{\text{HIGH}} = 0.693 \times (R_5 + R_4) \times C_4 = 0.693 \times 11\,\text{k}\Omega \times 100\,\mu\text{F} \approx 0.762\,\text{s}$$

$$t_{\text{LOW}} = 0.693 \times R_4 \times C_4 = 0.693 \times 1\,\text{k}\Omega \times 100\,\mu\text{F} \approx 0.069\,\text{s}$$

$$T = t_{\text{HIGH}} + t_{\text{LOW}} \approx 0.832\,\text{s}, \qquad f = \frac{1}{T} \approx 1.20\,\text{Hz}, \qquad \text{Duty Cycle} = \frac{t_{\text{HIGH}}}{T} \approx 91.7\%$$

- **Per color (2 pulses):** `~1.66 s`
- **Full traffic cycle (6 pulses):** `~4.99 s`

### CD4017 State Table

| `CD4017` Output | IC Pin | Active Signal | Meaning | Phase Count |
| :---: | :---: | :--- | :---: | :---: |
| `Q0` | `3` | Red LED (`D5`) | STOP | 1 of 2 |
| `Q1` | `2` | Red LED (`D5`) | STOP | 2 of 2 |
| `Q2` | `4` | Green LED (`D7`) | GO | 1 of 2 |
| `Q3` | `7` | Green LED (`D7`) | GO | 2 of 2 |
| `Q4` | `10` | Yellow LED (`D6`) | CAUTION | 1 of 2 |
| `Q5` | `1` | Yellow LED (`D6`) | CAUTION | 2 of 2 |
| `Q6` | `5` | Tied to `MR` (Pin `15`) | Reset to `Q0` | Auto-loop |

> Meanwhile, `U4` (`74192`) shares the same `NE555` pulse on `DN` (Pin `4`) and loops through **`2 → 1 → 0`** continuously via `TCD → PL` auto-reload.

---

## Components List (BOM)

| Ref. | Component | Qty | Value / Type | Role |
| :--- | :--- | :---: | :--- | :--- |
| `U2` | NE555 Timer IC | 1 | 8-pin DIP | Astable clock pulse generator |
| `U1` | CD4017 Decade Counter | 1 | 16-pin DIP | 6-state traffic light sequencer (`Q0–Q5`, `Q6 → MR`) |
| `U4` | 74192 Presettable Counter | 1 | 16-pin DIP | BCD down counter preset to `2` (`0010₂`) |
| `U3` | 7447 BCD-to-7-Segment Driver | 1 | 16-pin DIP | Active-low decoder for Common-Anode display |
| `DISP1` | 7-Segment Display | 1 | Common-Anode | Displays repeating `2 → 1 → 0` countdown |
| `D5, D7, D6` | Red, Green, Yellow LEDs | 3 (or 1 module) | 3-LED Traffic Module | Visual traffic indicators (module includes LED protection) |
| `R6–R12` | Current-Limiting Resistors | 7 | `220 Ω` | Protect each 7-segment bar (`QA–QG`) |
| `R5, R4, C4` | NE555 Timing Parts | 3 | `10 kΩ`, `1 kΩ`, `100 µF` | Set pulse period (`~0.83 s` / `~1.20 Hz`) |
| `C1, C2` | Decoupling Capacitors | 2 | `100 nF` | Smooth `+5V` rail and suppress false triggers |
| `C3` | Control Voltage Capacitor | 1 | `10 nF` | Stabilize `NE555` Pin 5 (`CV`) against noise |
| `SW1` | SPST Toggle Switch | 1 | On/Off | Start or pause clock pulses from `U2` Pin 3 |
| `PSU` | 9V Battery + +5V Regulator | 1 set | Breadboard module | Regulated `+5V DC` supply for all ICs |
| — | Breadboard & Jumper Wires | 1 set | Solderless | Prototyping and interconnections |
| *(Optional)* | `1N4148` Signal Diodes | — | Diode | Tested in early revisions; useful for isolating grouped outputs when expanding phases |

---

## Pinout & Wiring Summary

| IC | Pin Connections |
| :--- | :--- |
| **`U2` (NE555)** | `4 (R)`, `8 (VCC)` → `+5V` · `1 (GND)` → `GND` · `5 (CV)` → `C3 (10 nF)` → `GND` · `2 (TR)` shorted to `6 (TH)` → `R4`/`C4` node · `7 (DC)` → `R5`/`R4` node · `3 (Q)` → SPST switch → shared clock |
| **`U1` (CD4017)** | `14 (CLK)` ← shared clock · `13 (E)` → `GND` · `15 (MR)` ← `5 (Q6)` · `Q0/Q1 (3, 2)` → Red (`D5`) · `Q2/Q3 (4, 7)` → Green (`D7`) · `Q4/Q5 (10, 1)` → Yellow (`D6`) |
| **`U4` (74192)** | `4 (DN)` ← shared clock · `5 (UP)` → `+5V` · `14 (MR)` → `GND` · `1 (D1)` → `+5V` · `15, 10, 9 (D0, D2, D3)` → `GND` · `13 (TCD)` → `11 (PL)` · `3, 2, 6, 7 (Q0–Q3)` → `U3` `A–D` |
| **`U3` (7447)** | `7, 1, 2, 6 (A–D)` ← `U4` `Q0–Q3` · `3 (LT)`, `4 (BI/RBO)`, `5 (RBI)` → `+5V` · `13, 12, 11, 10, 9, 15, 14 (QA–QG)` → `R6–R12 (220 Ω)` → Common-Anode display (`COM` → `+5V`) |

---

## How to Build & Test

1. **Power Rails & Decoupling:** Feed a 9V battery through the `+5V` breadboard regulator module. Place `C1` and `C2` (`100 nF`) across `+5V` and `GND`.
2. **NE555 Clock:** Wire `U2` in astable mode using `R5` (`10 kΩ`), `R4` (`1 kΩ`), `C4` (`100 µF`), and `C3` (`10 nF`). Route Pin 3 through the SPST switch.
3. **CD4017 & LEDs:** Wire `U1` with `E` grounded, clock on Pin 14, paired outputs to Red/Green/Yellow, and `Q6` tied to `MR` (Pin 15).
4. **74192 Down Counter:** Preset `U4` to binary `2` (`D1 = +5V`, `D0/D2/D3 = GND`), tie `UP` to `+5V`, `MR` to `GND`, and link `TCD` → `PL`.
5. **7447 & 7-Segment:** Connect `U4` (`Q0–Q3`) to `U3` (`A–D`), tie `LT`/`RBI`/`BI/RBO` to `+5V`, and wire `QA–QG` via seven `220 Ω` resistors to the Common-Anode display.
6. **Shared Clock & Test:** Connect the switched `NE555` output to both `U1` Pin 14 and `U4` Pin 4, power on `+5V`, close the switch, and verify the traffic LEDs step every 2 counts while the display counts down `2 → 1 → 0`.

> [!WARNING]
> **Hardware Safety Rule:** Never connect a 9V battery directly to `74192` or `7447` TTL ICs — always regulate down to **`+5V DC`** first. Power off before moving jumper wires or rotating any IC.

> [!NOTE]
> In Proteus and the final 6-state build, `CD4017` output pairs are wired directly for simplicity. When building larger phase expansions on hardware, adding `1N4148` steering diodes prevents back-feeding between active HIGH and LOW outputs.

---

## How to Run the Proteus Simulation

1. Download or clone this repository.
2. Open **[`Traffic-Light-Controller.pdsprj`](Traffic-Light-Controller.pdsprj)** directly in **Proteus ISIS (v8.9 or newer)**.
3. Click **Play** and ensure the SPST clock switch next to `U2` Pin 3 is closed to watch the synchronized traffic light cycle and countdown display.

---

## Challenges & Solutions

1. **Locking the 7-Segment Strictly to `2 → 0`:** Standard decade counters cycle `0–9`. Solved by using the presettable `74192` down counter hardwired to binary `2` (`D1 = +5V`, `D0/D2/D3 = GND`) and connecting `TCD` to `PL` for automatic reload after `0`.
2. **Keeping Both Circuits Synchronized Without Noise Glitches:** Separate clocks drift quickly, and supply bounce can trigger double counts. Solved by routing one switched `NE555` Pin 3 line to both `CD4017` and `74192` and adding `100 nF` decoupling capacitors on the regulated `+5V` rail.
3. **Equal Signal Counts & Clean Reset Loop:** Unused `CD4017` outputs (`Q6–Q9`) would leave all LEDs dark. Solved by pairing `Q0–Q1` (Red), `Q2–Q3` (Green), and `Q4–Q5` (Yellow), and feeding `Q6` directly to `MR` (Pin 15) to loop cleanly back to `Q0`.

---

## Project Team & Supervision

- **Course:** Electrical Engineering
- **University:** Helwan National University (HNU)
- **Supervised by:** **Dr. Helmy El-Zoghby**

| No. | Student Name | Student ID |
| :---: | :--- | :---: |
| `1` | Abdelrahman Mohamed Nagah Ibrahim | `921230076` |
| `2` | Mohamed Ashraf Mohamed Attia | `921230114` |
| `3` | Karim Khaled Abdullah Ahmed | `921230101` |
| `4` | Youssef Mohamed Gamil Abdelkarim | `921230166` |
| `5` | Moaz Mohamed Mahmoud Mohamed | `921230146` |
