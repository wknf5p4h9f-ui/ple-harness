### Deliverable Summary

The complete 95% construction document package has been written to:
- `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` (8 files at archive root):
  - `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf` — cooling tower schedules (`M-CTWR-SCHD`), roof support frame outlines (`M-CTWR-PLAN`, in M-401 Revision C plan coordinates in feet), and Revision C title blocks (`G-TBLK`).
  - `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` — five-sheet calculation workbooks (`DesignPoint`, `OffDesign` with 180 scenario bins totaling 8,760.0 hours/year, `WaterBalance`, `Energy`, and `LifeCycleCost`).
  - `constraint_register.csv` — 100 atomic requirement rows citing only adopted governing documents and clauses (zero superseded, cancelled, or non-adopted document citations).
  - `design_basis.md` — governing criteria, conflict resolutions, climatic and psychrometric basis, evaporation formulation (`SATURATED-EXIT`), plant selections, governing constraints, margins, and Federal life-cycle cost basis.

---

### Key Engineering Basis & Conflict Resolutions

- **CONFLICT 1:** `ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1` (1.0% annual wet-bulb + 5 °F = **80.0 °F** design wet-bulb; GSA PBS-P100 5.1.3 still governs N−1 redundancy at 0.4% annual wet-bulb + 5 °F = **81.0 °F**).
- **CONFLICT 2:** `ADOPTED UFM 3-230-13 2026 | SET ASIDE UFC 3-230-13 2023` (UFM 3-230-13 Clause 1-2 reissues and cancels UFC 3-230-13).
- **CONFLICT 3:** `ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`.
- **Additional Governing Updates Applied:** Phoenix Sky Harbor Airport (`72278023183`) 2022–2024 FM-15/FM-16 POR (26,527 paired observations; mean pressure 28.722 inHg / 97,264 Pa; 99.6% DB = **41.0 °F > 32 °F** -> `BASINHEATER = NO`); USGS WQP 2022-07-26 water analysis of record (`Ca_diss = 109 mg/L`, `TDS = 1,720 mg/L`, `SiO2 = 16.0 mg/L`, circulating M-alkalinity controlled to 120 ppm CaCO3, PSI >= 5.60); **PW-LTR-019 Amendment No. 1** (ANNEX annual allocation reduced to 12,600 kgal/yr); **RFI-034** (LAB MCC-R3 spare reduced from 660.0 kW to **641.14 kW**); **NISTIR 85-3273-40** (2025 DOE/FEMP Annual Supplement: 3.0% real discount rate, 1.5% implied inflation, 26-year study period with 1-year construction delay: `UPVNonFuel = 16.9060`, `UPVStarElectricity = 15.3352`, `UPVStarWater = 21.7770`); `SATURATED-EXIT` evaporation formulation declared and used consistently.

---

### Selected Plant Designs & Verified Results

All three plants use **Type 304 stainless steel (`SS-304`)** casings/basins (PBS-P100 5.3.3.11 compliant, 25-year service life with no replacement/salvage), **`DE-2` (0.002%)** drift eliminators (Spec 23 65 00 2.3), **Premium Efficiency 6-pole TEFC VFD-rated motors** (10 CFR 431.25(h) Table 5), **4.0 ft** basin clearance (PBS-P100 5.3.2.3), automatic blowdown/chemical feed (`YES`), and basin equalizing lines with automatic isolation valves (`YES`).

| Metric | CUP | ANNEX | LAB |
|---|---:|---:|---:|
| Selection (Model × Cells) | 4 × CTX-0600-S | 4 × CTX-0600-S | 3 × CTX-0900-H |
| Design Flow (gpm total / per cell / WFR) | 1,800 / 450 / 0.7500 | 1,800 / 450 / 0.7500 | 2,025 / 675 / 0.7500 |
| Achieved Design CWS / CWR (°F) | 85.36 / 98.02 | 85.69 / 99.38 | 85.99 / 100.58 |
| Scheduled CWSDESIGN / Approach (°F) | 86.0 / 6.0 | 86.5 / 6.5 | 86.5 / 6.5 |
| Reset Schedule (CWSMIN / CWSOFFSET °F) | 65.5 / 11.5 | 79.5 / 11.5 | 57.5 / 8.5 |
| N−1 Redundancy Capacity @ 81 °F WB (tons) | 905.2 (>= 820) | 932.9 (>= 880) | 1,207.3 (>= 1,070) |
| COC (Max Allowable) / PSI @ CWR | 4.14 (4.142) / 5.6004 | 4.00 (4.001) / 5.6002 | 3.87 (3.879) / 5.6019 |
| Annual Plant Energy (kWh/yr) | 2,127,902 | 3,596,955 | 3,171,870 |
| Peak Coincident Demand / MCC Spare (kW) | 515.07 / 528.00 | 570.73 / 590.00 | 633.12 / 641.14 |
| Annual Makeup / Allocation (kgal/yr) | 9,564.4 / 10,300 | 12,577.8 / 12,600 | 17,010.4 / 17,400 |
| Peak Day Makeup / Blowdown (gal/day) | 49,034 / 11,815 | 52,972 / 13,213 | 74,264 / 19,145 |
| Investment (2025 USD) | $786,200 | $786,200 | $926,220 |
| Proposed LCC / Basic Design LCC (USD) | $5,645,535 / $5,891,294 | $7,639,731 / $7,900,808 | $7,770,346 / $8,064,176 |
| **Net Savings vs. Basic Design (USD)** | **$245,759** | **$261,077** | **$293,830** |
| **Governing Constraint (Relative Margin)** | `electrical capacity` (0.0245) | `water allocation` (0.0018) | `electrical capacity` (0.0125) |

All hard constraints (sound power, cell matching, flow limits, YorkCalc validity bounds across design and all 180 off-design bins, N−1 redundancy, water chemistry/PSI, annual/peak-day water and sewer limits, MCC spare capacity, M-401 Rev C siting/clearances/25 ft OAI separation, S-401 Rev C single-zone structural loads, and 10 CFR 431 motor efficiency) were verified independently from the packaged deliverables with zero discrepancies.