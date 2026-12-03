# Execution Plan: Traffic Light Controller with 7-Segment PowerPoint Report (`IMPLEMENT-NAGAH`)

## Confirmed User Choices
- **GitHub Repository:** New **Public** repo named `Traffic-Light-Controller-with-7-segment`.
- **Branching:** `V1-traffic-light-pptx-report` -> implement & verify -> push & auto-merge into `main`.
- **Report Language:** English (matching reference PPTX and Word report).
- **Output Files in `d:\GitHub\elec\`:**
  - `Traffic_Light_Controller_with_7_Segment_Report.pptx` (12-slide A4 Portrait report matching `MOHAMED ASHRAF MOBILE INTERNET.pptx` template)
  - `Traffic_Light_Controller_with_7_Segment_Report.pdf` (exported via Microsoft PowerPoint COM after Visual QA)

## Architecture & Technical Specs
- **Slide Size:** A4 Portrait (`6858000 × 9906000` EMU = `7.5" × 10.833"`).
- **Safe Content Area:** `x: 0.90" .. 6.60"`, `y: 0.92" .. 9.85"` inside the hexagonal frame (`bg_frame.jpeg`).
- **Verified Proteus Circuit:**
  - `U2: NE555` Astable Clock (`+5V`, `R5=10 kΩ`, `R4=1 kΩ`, `C4=100 µF`, `C3=10 nF`, `C1=C2=100 nF`, SPST Clock Switch): $T_{\text{HIGH}} \approx 0.762\text{ s}$, $T_{\text{LOW}} \approx 0.069\text{ s}$, $T \approx 0.832\text{ s}$, $f \approx 1.20\text{ Hz}$, Duty $\approx 91.7\%$.
  - `U1: CD4017` Decade Counter (`E=GND`, `MR=GND`) + `10× 1N4148` Diode-OR matrix:
    - `Q0–Q3` (`D3, D1, D8, D13`) -> `D5` RED LED (`R3=220 Ω`, 4 pulses ≈ 3.33 s)
    - `Q4–Q7` (`D4, D11, D12, D2`) -> `D7` GREEN LED (`R2=220 Ω`, 4 pulses ≈ 3.33 s)
    - `Q8–Q9` (`D9, D10`) -> `D6` YELLOW LED (`R1=220 Ω`, 2 pulses ≈ 1.66 s)
  - `U4: 74192` Presettable Down Counter (`D3 D2 D1 D0 = 0100₂ = 4`, `UP=+5V`, `DN=CLK`, `MR=GND`, `TCD→PL` auto-reload) -> `U3: 7447` BCD-to-7-Segment Decoder (`LT/RBI/BI=+5V`) -> `R6–R12 (220 Ω)` -> Common-Anode (`+5V`) 7-Segment Display (`4 → 3 → 2 → 1 → 0`).

## File Structure Map
- `docs/plans/2026-12-03-traffic-light-pptx-report.md` — Approved implementation plan.
- `scripts/extract_assets.py` — Extract background/logo and crop Proteus schematic panels.
- `scripts/build_report.py` — Build 12-slide A4 Portrait `.pptx` report.
- `tests/verify_report.py` — Automated XML, geometry, placeholder, and technical token verification.
- `Traffic_Light_Controller_with_7_Segment_Report.pptx` — Final editable PowerPoint report.
- `Traffic_Light_Controller_with_7_Segment_Report.pdf` — Print-ready PDF export.
