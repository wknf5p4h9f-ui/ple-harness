### Final Deliverable Summary — Building 4410 Division 26 Project Specifications

The complete final submittal package has been written and verified at:
- `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` (371,059 bytes)

#### Archive Contents
1. **Tailored Division 26 Project Specifications (`specs/`)** — edited directly from the furnished Unified Facilities Guide Specifications (`.SEC` masters) for Army Design-Bid-Build in inch-pound units, with all designer notes, non-Army/Design-Build tailoring, non-project scope, invalid cross-references, and unresolved brackets/blanks removed, and all References and Submittals (`G, DO` / `G, RO` per SOW 3.7) reconciled:
   - `specs/26 05 73.docx` — `POWER SYSTEM STUDIES` (164 paragraphs)
   - `specs/26 20 00.docx` — `INTERIOR DISTRIBUTION SYSTEM` (971 paragraphs)
   - `specs/26 24 13.docx` — `SWITCHBOARDS` (429 paragraphs)
   - `specs/26 32 15.docx` — `ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES` (1,710 paragraphs)
   - `specs/26 36 23.docx` — `AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH` (330 paragraphs)
   - `specs/26 51 00.docx` — `INTERIOR LIGHTING` (493 paragraphs)
   *(Sections `26 05 48`, `26 08 00`, `26 41 00`, and `26 56 00` are delivered under Task Order 0003 per SOW 3.9 and retained only as valid cross-references.)*

2. **Electrical Design Basis Workbook (`design_basis.xlsx`)** — 7 sheets generated programmatically from a single verified calculation source (`/tmp/results.json`) and independently rechecked from scratch (`/tmp/recheck.py`):
   - **`Sections`** (6 rows): Delivered Division 26 sections with basis of inclusion.
   - **`Feeders`** (17 rows): All 17 active power/service feeders extracted from `BLDG4410-E_RevC.ifc` (excluding `E-SUPERSEDED`, `TELECOMMUNICATIONS`, and `FIRE ALARM`), sized per `FDB-01`, `CDS-7`, `RDS-1`, and `IES-26` 4.5–4.6 to minimize total copper without over-sizing while meeting 75 °C ampacity, voltage drop (≤ 3% normal/optional standby; ≤ 2% emergency at 0.9 PF lagging), and ≤ 40% raceway fill:
     - `MSB` (251.5 ft, 1250 A, 480 V): 5 sets of 4-#250 kcmil + #4/0 EGC in 4 in PVC40 (1.58% VD, 14.99% fill)
     - `HM1` (195.0 ft, 310 A, 480 V): 2 sets of 4-#2/0 + #2/0 EGC in 3 in RMC (1.24% VD, 14.60% fill)
     - `LE1` (10.0 ft, 125 A, 208 V, emergency): 1 set of 4-#1 + #1 EGC in **1.5 in EMT** (upsized from defective 1.25 in EMT in BIM, reducing fill from 51.27% to 37.67%; 0.17% VD)
     - `GEN-ATSL` (219.0 ft, 60 A, 480 V, emergency): 1 set of 4-#4 + #4 EGC in 1.25 in PVC40 (1.45% VD ≤ 2.0%, 26.67% fill)
     - All 17 feeders verified 100% compliant (independent recheck: 0 discrepancies > 0.02%).
   - **`ShortCircuit`** (11 rows): Recomputed per `SCB-01` using current `UP-4410 Rev 2` / `DD-03` (1000 kVA utility transformer, Z = 5.75%, X/R = 6.5; 250 MVA primary, X/R = 12), BIM Rev C routed lengths, final feeder conductors, and `E-601` motor contributions (independently verified via direct Ohm method, 0 discrepancies > 1%):
     - **480Y/277 V**: `MSB` 17.08 kA → **18 kA**; `H1A` 15.18 kA → **18 kA**; `ATS-E` 15.16 kA → **18 kA**; `HE1` 14.24 kA → **18 kA**; `HM1` 11.27 kA → **14 kA**; `H2A` 10.39 kA → **14 kA**; `ATS-L` 10.87 kA → **14 kA**.
     - **208Y/120 V**: `LP1A` 5.86 kA, `LP2A` 4.06 kA, `LC1` 2.79 kA, `LE1` 2.86 kA → **10 kA** minimum (UFC 3-520-01 3-2).
   - **`Photometric`** (36 rows): Full point-by-point direct + interreflected flux evaluation per `PCB-01` using `L1.ies`–`L5.ies`, `A-601` reflectances, `BLDG4410-E_RevC.ifc` room geometry, and LLF = 0.81 at 2.5 ft work plane. All 36 spaces pass IES-26 11.6 illuminance (±10%) and uniformity (+10%) limits at minimum compliant luminaire quantities (total connected load **9,815 W** over **38,400 sq ft** = **0.25560 W/sq ft** ≤ 0.285 W/sq ft limit of IES-26 11.7).
   - **`StepLoad`** (2 rows): Minimum compliant 2-step transfer sequence per `GSB-01` paras 5–6 for `GEN-1` (150 kW / 187.5 kVA, Xd'' = 0.12 pu; total running load 144.0 kVA / 115.2 kW ≤ 150 kW):
     - Step 1: `EGRESS-LTG, FIRE-ALARM, COMM-MNS, ELEV-CTRL, AHU-1, CHWP-1` — 181.8 kVA start, **10.42%** voltage dip (≤ 15%), **1.43 s** recovery (≤ 3.0 s).
     - Step 2: `AHU-2, CHWP-2, EF-1-4, RECEPT-HE1` — 185.0 kVA start, **10.13%** voltage dip (≤ 15%), **1.41 s** recovery (≤ 3.0 s).
   - **`Register`** (59 rows): Governing requirements traced by document, revision/change, and exact clause across SOW, DD-03, UP-4410 Rev 2, Federal Regulations (FAR 11.002, FAR 36.202, 10 CFR 431 Subpart K, 10 CFR 433, 29 CFR 1910.303, 40 CFR 60 Subpart IIII), UFCs (1-200-01 C4, 3-501-01, 3-520-01 C1, 4-010-01 C3, UFS 1-300-02), IES-26 Rev 4, OPR Rev B, 65% DRCs, and G-001/S-001.
   - **`Findings`** (11 rows): Major furnished-document and design defects identified and resolved:
     - **FND-01**: `OPR Rev B 5.3` early mandate of 10 CFR 431.196(a)(3) (April 23, 2029) transformer efficiency for June 2028 delivery is met by only **one brand (`Powersmiths`)** in the DOE CCMS database across 45, 75, and 112.5 kVA — a de facto sole-source restriction violating FAR 11.002(a)(1)(i)–(ii) with no J&A; resolved in `26 20 00` to legally applicable 10 CFR 431.196(a)(2) levels (98.40%, 98.60%, 98.74%) for pre-April 23, 2029 manufacture.
     - **FND-02**: `SCB-01 Table 2` superseded by `DD-03`/`UP-4410 Rev 2` (750 → 1000 kVA) and Rev C routed lengths; recomputed all 11 buses.
     - **FND-03**: `BLDG4410-E_RevC.ifc` Feeder `LE1` 1.25 in EMT yields 51.27% fill (> 40%); upsized to 1.5 in EMT (37.67% fill).
     - **FND-04**: `E-601 Rev C` 35% feeder callouts (e.g., `LE1` #6 AWG for 125 A load; `MSB` 6×#600 oversized; missing callouts for transformers/generator feeders); re-engineered all 17 feeders.
     - **FND-05**: `BLDG4410-E_RevC.ifc` interior lighting fails IES-26 11.6 in Rooms 102 (22.6 fc) and 116 (21.1 fc), severely over-lights Rooms 140, 198, and 280, and violates whole-building LPD (0.2940 > 0.285 W/sq ft); corrected to 0.2556 W/sq ft with all 36 rooms passing.
     - **FND-06**: `E-701 Rev C` panelboards violate UFC 3-520-01 3-2.1 (LP2A 7.6% spare ampacity < 15%; all 8 panels 7.1%–11.9% empty space < 15%) and 3-2.12 (11.4%–60.5% phase imbalance > 5%) and misidentify 208 V "fed from" sources; flagged for Rev D schedule revision and enforced in `26 20 00`.
     - **FND-07–FND-11**: Reconciled `SOW Table 1` VFD note vs `M-601` across-the-line starters and `E-601` vs `M-601` HE1 motor FLA (77.6 A vs 103.4 A, verified no rating impact), single-block ATS-E voltage dip failure (16.94% > 15%), `LE1` fire-alarm dedicated leg note per UFC 3-520-01 3-2.7, `E-SUPERSEDED` BIM exclusion, and UFGS master cross-reference/default cleanup.