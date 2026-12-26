The lateral wind design package for **Building A2 (Northern Divide Data Campus, Lewis and Clark County, Montana)** has been completed and packaged in:

- **`/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`**

containing the five required deliverables:

1. **`lateral_schedule.xlsx`** — All nine required worksheets (`DeckZones`, `ChordSchedule`, `Piers`, `ShearWalls`, `Diaphragm`, `Chords`, `Drift`, `Convergence`, `Cost`) populated at ASD (`0.6W`) from the L2 semi-rigid `DIAPH-MT 1.0` analysis with exact template headings and zero blank or placeholder cells.
2. **`diaphragm_plan.dxf`** — Plan view drawings on the building grid in feet carrying all seven required layers (`S-DIAP-SHEAR`, `S-DIAP-ZONE`, `S-WALL-REAC`, `S-CHRD`, `S-COLL`, `S-ANNO-TEXT`, `S-GRID`), explicitly labelled for both `TRANSVERSE` (W01) and `LONGITUDINAL` (W07) wind directions and stating on their face that all reported loads are **ASD (`0.6W`)**.
3. **`constraint_register.xlsx`** — Worksheet `Register` (114 rows, `<= 150` judged limit) citing only active governing documents and clauses (excluding superseded `Rev 0`, `A-101 Rev A`, `PC-S02 Rev 1`, `PC-S01`, and Building A1 `Hall B` documents), verified with `regscan.py` for zero missing governing clauses.
4. **`calculations.pdf`** — 7-page `8.5 x 11 in` portrait calculation package stating ASD (`0.6W`) on every page, covering design basis, wind pressures, parapet and screen wall cantilever transfer, `DIAPH-MT 1.0` verification against `VE-1` and L1/L2/L3 mesh convergence, diaphragm reactions and unit shears, chord/collector design, precast panel/pier/connection checks, and installed cost summary.
5. **`design_basis.md`** — Design basis narrative containing Table 1 (all 9 required parameter items), Table 2 (governing scenario for all 6 wall lines `S, E, N1, W, N2, E2`), and complete resolution of all conflicts across the issued and archived document set.

### Key Engineering Results (All Loads ASD = `0.6W`; Stability `0.6D + 0.6W`)

- **Governing Wind Parameters:** Risk Category III, Exposure C, $V = 115\text{ mph}$, $K_d = 0.85$, $K_{zt} = 1.19$ (`TS-2026-02`), $z_g = 3,940.0\text{ ft}$ (`ALTA-2025-77`) $\Rightarrow K_e = 0.8671$, $h = 28.00\text{ ft}$, $q_h = 28.75\text{ psf}$, $q_p(31\text{ ft}) = 29.37\text{ psf}$, and $q_p(36\text{ ft}) = 30.31\text{ psf}$ at the integral north precast mechanical screen wall (`N108–N111`, $X = 96\text{–}168\text{ ft}$).
- **As-Built Geometry & Piers:** Net roof diaphragm area = $39,600\text{ sf}$ (L-shaped plan with $60 \times 40\text{ ft}$ NE generator yard notch and $40 \times 30\text{ ft}$ mechanical well opening). All 63 precast panels from `NDDC-A2_Federated_Model_2026.ifc` yield **73 active piers**, including the field-cut opening `S14-O1` in panel `S14` ($2.50\text{ ft}$ west leg retained; $1.50\text{ ft}$ east leg $< 2.0\text{ ft}$ neglected per `EOR-NDDC-A2-S01` Rev 2 §5.4).
- **Analysis Verification & Convergence (`DIAPH-MT 1.0`):**
  - Benchmark `VE-1` matched all seven published targets (`240` elements, `273` nodes, `20.00 kips` resultant, `10.00 / 10.00 kips` wall reactions, `185.2 plf` max shear, `2.57 kips` max chord force, `0.1669 in` max displacement).
  - Mesh convergence on Wall Line `W` reaction in `W01`: `L1 (10 ft)` = `48.886 kips`, `L2 (5 ft, 1,584 elems)` = `49.101 kips`, `L3 (2.5 ft, 6,336 elems)` = `49.199 kips` $\Rightarrow$ relative change `0.198% <= 5.0%` (**PASS**).
- **Governing Shear Wall Reactions (ASD, L2):** `S` = `34.07 kips` (`W07`), `E` = `21.34 kips` (`W05`), `N1` = `23.49 kips` (`W07`), `W` = `49.10 kips` (`W01`), `N2` = `22.74 kips` (`W03`), `E2` = `45.04 kips` (`W01`).
- **Design & Acceptance Compliance:**
  - **Roof Deck (`DeckZones`):** 4 distinct CDS-B36 types (`D22-36/4-2`, `D22-36/4-4`, `D22-36/7-2`, `D20-36/7-4`; `<= 4` cap per `OBD-NDDC-A2` §4.6), with `1.15` stiffness-only span adjustment in Zone `Z22` ($G' = 20.47\text{ kip/in}$, $S_a = 417.02\text{ plf}$). Max utilization = **95.3%** (`Z33`: `653.0 / 685.11 plf`, **PASS**).
  - **Chords & Collectors (`ChordSchedule`):** `C-E2 = PL12x3/4`, all other 11 chord/collector lines = `PL3x3/8`. Max utilization = **49.6%** (`C-N2`, **PASS**).
  - **Deflections (`Drift`):** Max relative diaphragm deflection = **0.3118 in (X)** and **0.5416 in (Y, W01)** `<= 0.55 in` (**PASS**); max pier drift = **0.0407 in** `<= h/400 = 0.84 in` (**PASS**).
  - **Precast Connections (`Piers`):** All 63 panels satisfy B1 base shear (`<= 1.40 kip/ft`, governing `E201` = `13.64 / 14.00 kips`, **97.4%**, **PASS**); **198 Type E1 embeds** satisfy both `4.20 kips/embed` strength and `<= 8 ft 0 in` o.c. (min 2) spacing; **12 Type T1 base tie-down assemblies** provide overturning stability under `0.6D + 0.6W` (**PASS**).
  - **Total Installed Cost (`Cost`):** **$223,683.93** (**$86,316.07 / 27.8% below** the $310,000 cap of `OBD-NDDC-A2` §4.7).
- **Independent Verification (`/tmp/recheck.py`):** From-scratch recomputation from raw IFC, wind CSV, and catalogue files confirmed all governing quantities match `/tmp/results.json` and the extracted deliverables within `<= 0.014%`.