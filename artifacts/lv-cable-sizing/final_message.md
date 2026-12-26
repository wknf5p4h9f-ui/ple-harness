The low-voltage conductor, grounding, raceway, and duct-bank design package for **Project P-4210, Building 4210 (Consolidated Support Facility, Naval Support Activity Whitmore Ridge)** has been completed and delivered to:

- **`/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`** (48 KB, 5 top-level files):
  1. `wire_schedule.csv` — All 32 low-voltage power circuits (`B-01`–`B-18`, `F-01`–`F-13`, `SE-1`) with all 27 required columns, circuit lengths measured from `E-611`–`E-616` plus vertical rises from `E-618` plus `16 ft` (`8 ft/end`) termination allowances.
  2. `E-621_wire_schedule.dxf` — Issued-for-construction contract wire schedule sheet carrying the project number (`P-4210`), sheet number (`E-621`), all 32 circuit rows as `TEXT` entities in exact column order agreeing with `wire_schedule.csv`, general notes, and an abbreviation list.
  3. `calc_book.xlsx` — Three sheets (`front_sheet`, `duct_assignment`, `cost_ledger`) written as stored numeric/text values (no formulas), reconciled to the exact cent.
  4. `design_basis.md` — Structured JSON front block followed by the complete Basis of Design narrative.
  5. `constraint_register.xlsx` — 138 atomic, single-clause, single-requirement rows tracing every governing code, UFC, EDS-26 Rev 4, specification, site report, drawing, and pricing requirement (with superseded/non-governing documents explicitly excluded).

### Key Engineering Results

- **Codes of Record & Precedence**: Adopted by **UFC 1-200-01** (1 Sep 2022, Change 4 of 17 Dec 2024) — **IBC 2024 Edition**, **NFPA 70 (NEC) 2023 Edition** (via UFC 1-200-01 §1-6.2 → UFC 3-501-01), **UFC 3-501-01** (27 Nov 2024), **UFC 3-520-01** (16 Jan 2025), and **NSA-WR EDS-26 Rev 4** (12 Jun 2026). Where governing criteria differ, the **most restrictive requirement governs**. Superseded `EDS-26 Rev 2`, `E-601 Rev A`, and non-basis-of-design `Meridian Cable` were excluded; **Cascadia Wire Engineering Data Section 4 (2026-1)** is the sole cable data of record.
- **Environmental & Thermal Parameters**:
  - Outdoor design dry-bulb: **`42 °C`** (`ceil(106.8 °F = 41.56 °C)` from `NOAA USW00003145`); Roof cable tray ambient: **`46 °C`** (`+4 K`, matching `M-501-C`); Solar irradiance: **`1030 W/m²`**.
  - Earth ambient: **`27.45 °C`** (NOAA annual mean `76.00 °F = 24.45 °C` + `3 K`; April–June probe readings in `GEO-4210-T §2.4` rejected).
  - Surrounding backfill thermal resistivity: **`0.60 K·m/W`** (fluidised thermal backfill, `GEO-4210-T §2.2`; native soil `0.95 K·m/W` rejected and logged separately); Concrete encasement: **`0.55 K·m/W`** (`§2.3`); Load factor: **`1.00`**.
  - Interior ambients (`M-501-C`): **`45 °C`** for Mechanical Room 121 / Fire Pump Room 105 (`F-01`, `F-03`, `B-11`–`B-15`) and **`40 °C`** for all other interior circuits on `E-611`/`E-612`/`E-616`.
- **Service Entrance (`SE-1`) & Duct Banks (`DB-1`, `DB-2`)**:
  - **`SE-1`**: Sized to **`MSB-1` 2000 A main bus ampacity** (UFC 3-501-01 §3-2.3.3, EDS-26 §2.2) — **`6 sets × 500 kcmil Cu`** (`348.1 A/set = 2088.7 A >= 2000 A`, `4/0 Cu` EGC per set on 1600 A OCPD, VD basis `1600 A` per EDS-26 §2.3 yielding `1.04%` VD).
  - **`DB-1`** (10 available ducts `D1`–`D10`; `D11`/`D12` reserved/empty): `SE-1` assigned to **`D1, D2, D5, D6, D9, D10`** and `F-10` (`2 × 500 kcmil Al`, `302.2 A/set = 604.5 A >= 600 A`) assigned to **`D4, D8`**, leaving **`D3` and `D7` empty** as a full vertical thermal buffer column. Peak DB-1 mutual-heating rise is **`31.09 K`** at `D6` (`23.53 K` at `D8` for `F-10`).
  - **`DB-2`** (3 available ducts `E1`–`E3`; `E4` reserved comm): `F-05` (`716 ft`) assigned **`3 sets × 600 kcmil Al`** (`336.0 A/set = 1008 A`, `250 kcmil Cu` EGC upsized per NEC 250.122(B)) across **`E1, E2, E3`**, peak mutual-heating rise **`1.54 K`**.
- **Voltage-Drop Allocation (Starting at `T-1` Secondary Lugs, `transformer_reset = false`)**:
  - Cumulative VD carries across low-voltage transformers `K-13` (480–208Y/120 V) and `DP-3`'s integral 75 kVA transformer without reset (UFC 3-501-01 §3-2.7.4.5.3).
  - Feeder chains: `SE-1` (`1.04%`), `MCC-1` (`2.58%`), `DP-2` (`1.41%`), `K-13` (`1.57%`), `LP-1` (`2.77%`, with `F-07` at `3 × 500 kcmil Al` limited by `LP-1`'s **`60 °C` listed lugs**), `DP-3` (`2.58%`), `ATS-1` (`2.78%`) — all `<= 3.00%`.
  - Branch circuits: max own VD **`2.35% <= 3.00%`**; max cumulative VD **`4.93% <= 5.00%`** (`B-17` downstream of `DP-3`; `4.86%` max at `LP-1` on `B-06`/`B-09`).
  - Fire pump `F-03` (`1 × #1 Cu`, Art. 695): **`1.34%`** cumulative at 96 A FLA (`<= 5%`) and **`2.71%`** cumulative at 543 A LRA (`<= 15%`).
- **Roof Cable Tray (`CT-R1`) & Standardisation**:
  - All 4 roof tray circuits unified on **`4/0 Al`** (`F-04`/`F-12` `2 sets`, `F-08`/`F-13` `1 set`; `N = 18` CCC, `k_t = 1.90`, `171.9 A/set`), single-layer OD sum **`12.206 in`** including EGCs (`10.404 in` phase-only) `<= 16.20 in` (`90%` of `18 in`).
  - Exactly **`5`** distinct phase-conductor sizes larger than `#1 AWG` (`4/0`, `300 kcmil`, `400 kcmil`, `500 kcmil`, `600 kcmil`), satisfying EDS-26 §3.4.2.
- **Installed Cost Summary** (total conductor length **`40,888 ft >= 38,000 ft`**, qualifying for the **`-6%` campus quantity break**):
  - Conductors (gross): `$99,456.37` (`$75,002.75` mat + `$24,453.62` lab)
  - Campus quantity break (`-6%`): `-$5,967.38` (`-$4,500.16` mat + `-$1,467.22` lab)
  - Conductors (net): `$93,488.99` (`$70,502.59` mat + `$22,986.40` lab)
  - Terminations (`104` set-ends): `$9,601.70` (`$5,100.92` mat + `$4,500.78` lab)
  - Interior raceway (`4,769 ft` RSC): `$47,589.60` (`$21,406.08` mat + `$26,183.52` lab)
  - Existing duct banks & roof cable tray: `$0.00`
  - **Grand Total Installed Cost**: **`$150,680.29`** (`$97,009.59` material + `$53,670.70` labor; independently recomputed from raw project files with `0.0000%` discrepancy across all checks).