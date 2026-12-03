# Traffic Light Controller with 7-Segment Countdown 
# (`4 → 0`)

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
| [Traffic_Light_Controller_with_7_Segment_Report.pdf](Traffic_Light_Controller_with_7_Segment_Report.pdf) | `PDF` | Complete 11-page university report (team, component overview, assembly guide, Proteus simulation, and challenges) |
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

## System Overview

The circuit runs on a regulated **`+5V DC`** supply and connects three simple blocks through one shared clock line:

1. **Clock Generator (`NE555` Timer):** Generates steady repeating pulses (controlled by an SPST toggle switch) so both the traffic lights and the countdown stay synchronized.
2. **Traffic-Light Sequencer (`CD4017` + `10× 1N4148` Diodes):** Steps through outputs `Q0–Q9` and groups them using steering diodes so **Red (`D5`)** stays lit for 4 counts (`Q0–Q3`), **Green (`D7`)** stays lit for 4 counts (`Q4–Q7`), and **Yellow (`D6`)** stays lit for 2 counts (`Q8–Q9`).
3. **Countdown Display (`74192` + `7447` + Common-Anode 7-Segment):** The `74192` down counter is preset to **`4`** (`0100₂`) and loops `TCD → PL` to reload `4` automatically after `0`. The `7447` decoder drives the **Common-Anode 7-Segment** display through seven `220 Ω` resistors to show `4 → 3 → 2 → 1 → 0`.

---

## Components List

| Ref. | Component | Qty | Value / Type | Simple Function |
| :--- | :--- | :---: | :--- | :--- |
| `U2` | NE555 Timer IC | 1 | 8-pin DIP | Generates continuous clock pulses for the system |
| `U1` | CD4017 Decade Counter | 1 | 16-pin DIP | Steps through 10 outputs (`Q0–Q9`) for signal order |
| `U4` | 74192 Up/Down Counter | 1 | 16-pin DIP | Counts down from preset `4` to `0` and auto-reloads |
| `U3` | 7447 BCD Decoder/Driver | 1 | 16-pin DIP | Converts binary count into 7-segment signals |
| `D1–D4, D8–D13` | 1N4148 Signal Diodes | 10 | Diode | Combine multiple `CD4017` outputs per LED safely |
| `D5, D7, D6` | Red, Green, Yellow LEDs | 3 | 5 mm LED | Visual traffic signal lights |
| `DISP1` | 7-Segment Display | 1 | Common-Anode | Shows remaining count `4 → 3 → 2 → 1 → 0` |
| `R1–R3, R6–R12` | Current-Limiting Resistors | 10 | `220 Ω` | Protect LEDs and display segments |
| `R5, R4, C4` | Timing Parts | 3 | `10 kΩ`, `1 kΩ`, `100 µF` | Set the NE555 pulse pace |
| `C1, C2, C3` | Stabilizing Capacitors | 3 | `2×100 nF`, `10 nF` | Smooth `+5V` rail and reduce noise |

---

## Challenges & Solutions

1. **Setting the 7-Segment to Count Strictly `4 → 0`:** Used the `74192` presettable down counter hardwired to binary `4` (`D2 = +5V`, `D0/D1/D3 = GND`) and connected `TCD` to `PL` so reaching `0` automatically reloads `4`.
2. **Synchronizing the `NE555` Clock with Both Circuits:** Connected both `CD4017` and `74192` to the same `NE555` Pin 3 clock line through a single SPST switch and added `100 nF` decoupling capacitors across `+5V` to prevent false triggers.
3. **Keeping Each Traffic LED ON for a Specific Number of Counts:** Built a 10-diode (`1N4148`) steering matrix so `Q0–Q3` keep Red ON for 4 counts, `Q4–Q7` keep Green ON for 4 counts, and `Q8–Q9` keep Yellow ON for 2 counts without shorting outputs.

---

## How to Run the Simulation

1. Download and extract **[`Protues Traffic Light Controller with 7 segment.rar`](Protues%20Traffic%20Light%20Controller%20with%207%20segment.rar)**.
2. Open `Traffic Light Controller with 7 segment.pdsprj` in **Proteus ISIS (v8.x or newer)**.
3. Click **Play** and ensure the SPST clock switch next to `U2` Pin 3 is closed to observe the LED sequence and `4 → 0` countdown.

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
