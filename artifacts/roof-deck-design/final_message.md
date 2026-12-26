The roof deck design for **DC-2 Helena Data Centre — Building A** has been completed, independently rechecked, and packaged into:

- **`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`**
  - `deck_design.xlsx` (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`)
  - `roof_deck_plan.dxf` (`S-DECK-ZONE`, `S-DECK-TEXT`, `S-FRAMING`, `S-OPENING`, in project grid feet)
  - `constraint_register.xlsx` (`Register`, 114 governing source-verified rows)
  - `design_basis.md` (document precedence, load bases, FEA & classification narrative, zoning & cost rationale)

---

### Key Engineering Results

#### 1. Governing Documents & Conflict Resolution
- **Geometry of record**: `DC2-A-STR Rev C` (IFC, mm converted at 304.8 mm/ft), coordinated with `A-201 Rev C`, `M-401 Rev C`, `S-101 Rev 3`, and `S-501 Rev 2` per **T-118**. `A-201 Rev B` (superseded, showing `SCR-N` at y = 158 ft) is discarded; `SCR-N` sits at y = 164 ft (south face y = 163.67 ft) and `SCR-E` at x = 216 ft, y = 24–144 ft. `DC1-RTU-11` and `DC1-EF-3` (existing DC-1 Building B) are excluded.
- **Criteria**: `EOR-DC-RD-01 Rev 2` supersedes `Rev 1` (requiring unreduced `Lr = 20 psf` on deck, 4-direction windward/leeward + parapet snow drifts, `20%` of `pf` in seismic weight, computed diaphragm classification, `<= 14` rectangles, and `>= 36/7`, `ns >= 3` at perimeter/opening zones).
- **Snow & Seismic**: `SNOW-2026-014 Rev 0` (`pg = 63 psf`, RC II basis, 4,880 ft) governs over `Met_Station_Records_Canyon_Ferry.csv`; `USGS_ASCE7-22_RC-III_SiteClass-D` (`SDS = 0.44`, `SD1 = 0.24`, SDC D) governs over the 2019 preliminary RC-II/Site Class C file.
- **Product & Procurement**: `NORDECK B-36` (2026) governs over the discontinued Butte archive design. Per `OBD-DC2-A Section 5` (9-week limit) and `Deck_Stock_Availability_2026-07.xlsx`, **16 gage (14-week mill order) is excluded**; per `NORDECK Cl. 6.4`, button punch (`BP`) is restricted to 20 gage and thinner and excluded from 18 gage.

#### 2. Design Basis & Key Snow Drifts
- **Snow**: `pg = 63 psf`, `Ce = 0.90`, `Ct = 1.0`, `Is = 1.10` (applied once) → `pf = 43.66 psf`, `gamma = 22.19 pcf`, `hb = 1.968 ft`.
  - `MEP-PH-1` face `W`: peak surcharge = **`104.28 psf`**, band `60.00 ft` → `41.20 ft` (leeward governs)
  - `SCR-N` face `S`: peak surcharge = **`89.46 psf`**, band `163.67 ft` → `147.54 ft` (windward governs)
  - `PARAPET` face `N`: peak surcharge = **`34.01 psf`**, band `179.33 ft` → `167.07 ft` (truncated windward from inside face)
  - `RTU-1` face `E`: peak surcharge = **`98.17 psf`**, band `36.00 ft` → `53.70 ft` (windward governs)
- **Live & Wind**: `Lr = 20 psf` (unreduced); `qh = 29.93 psf`, `a = 12.8 ft`; C&C net uplift = `-101.2 / -74.2 / -47.3 / -32.3 psf` (Zones 3 / 2 / 1 / 1-prime); MWFRS wind = `118.0 kip` (X) and `152.0 kip` (Y).
- **Seismic**: `SDS = 0.44`, `Ie = 1.25`, `R = 3.25`, `Omega_0 = 2.0`, `W_seismic = 18.0 + 0.20 × 43.66 = 26.73 psf`, `Fpx = 195.43 kip`.

#### 3. Selected Roof Deck Zoning, Performance & Installed Cost
The roof (`42,192 sf` decked area, omitting all 28 6×6 ft cells touched by `RO-1`, `RO-2`, and `RO-3` `[180,210]×[60,84]`) is partitioned into **3 zones**, **14 rectangles**, **2 gages (18 & 22)**, and **3 attachment patterns**:

| Zone | Deck Spec | G' (kip/in) | Area (sf) | Rects | Gov. Scen. | Shear D/C (plf) | Gravity D/C (psf) | Uplift D/C (psf) |
|---|---|---:|---:|---:|---|---:|---:|---:|
| **Z1** | 18 ga, 36/9, SCREW-10, ns=5 | 45.6 | 8,640 | 2 | `S04` | 957.9 / 1225.7 (0.78) | 160.94 / 177.0 (0.91) | 101.20 / 126.05 (0.80) |
| **Z2** | 18 ga, 36/7, SCREW-10, ns=3 | 26.8 | 17,784 | 8 | `S02` | 636.5 / 742.7 (0.86) | 160.94 / 177.0 (0.91) | 74.22 / 99.44 (0.75) |
| **Z3** | 22 ga, 36/9, BP, ns=4 | 17.6 | 15,768 | 4 | `S04` | 495.3 / 521.5 (0.95) | 103.51 / 106.0 (0.98) | 74.22 / 79.99 (0.93) |

- **Diaphragm FEA (`semi-rigid` in all scenarios)**:
  - `S05` (Wind X): `q_max = 396.3 plf`, `delta = 0.515 in`, `chord = 11.74 kip`, `collector = 15.68 kip`
  - `S06` (Wind Y): `q_max = 733.3 plf`, `delta = 1.066 in`, `chord = 23.49 kip`, `collector = 16.39 kip`
  - `S07` (Seismic X): `q_max = 663.3 plf`, `delta = 0.828 in`, `chord = 19.55 kip`, `collector = 28.33 kip`
  - `S08` (Seismic Y): `q_max = 957.9 plf`, `delta = 1.360 in <= 1.60 in`, `chord = 30.32 kip <= 38.0 kip`, `collector = 21.70 kip` (`2× = 43.40 kip <= 58.0 kip`)
  - `S10` (Seismic X, `Omega_0 = 2.0`): `collector = 56.67 kip <= 58.0 kip` (deliberately softening the South perimeter strip `Z3` with 22 ga BP keeps Grid A collector splice below 58.0 kip while stiff `Z1` end zones keep `S08` deflection below 1.60 in).
- **BOM & Installed Cost (`CP-RD-2026`)**:
  - `deck area 18 gage`: `26,424 sf` | `deck area 22 gage`: `15,768 sf`
  - `support fasteners`: `19,120 ea` | `sidelap connectors`: `8,868 ea` (`5,364` SCREW-10 + `3,504` BP)
  - **Total installed cost**: **`$218,128.36`** (deck `$164,886.48`, fasteners `$25,812.00`, sidelaps `$7,289.88`, indirects `$20,140.00`).