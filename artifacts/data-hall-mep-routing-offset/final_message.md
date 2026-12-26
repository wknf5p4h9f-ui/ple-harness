### Deliverables Produced

1. **`output/solution.py`** (68 KB) — Self-contained deterministic Python script using `ifcopenshell==0.8.4` and `numpy` only, with all drawing dimensions, equipment schedules, sprinkler positions, routed service segments, busway supports, service drops/terminations, and `Pset_DCM_*` diagnostics baked in as literals (no PNG reads, no `/tmp` reads, no network). Executes in ~3.6 s headless and writes IFC4 output to `sys.argv[1]` (default `output/model.ifc`).
2. **`output/model.ifc`** (489 KB) — Generated IFC4 coordination model in millimetre project units (`MILLI` `METRE`), 2D profiles only, full spatial hierarchy (`IfcProject → IfcSite → IfcBuilding → IfcBuildingStorey → IfcSpace`), 341 solid elements with zero geometry failures.
3. **`output/reconciliation.json`** (9.7 KB) — Complete drawing-note reconciliation log mapping 15 numeric clearances, dimensions, and code spacing rules across all seven sheets (`A-101`, `A-301`, `A-601`, `A-602`, `E-101`, `F-101`, `M-101`) to their applied values and achieved metrics.

---

### Coordination Background Rebuilt (235 Elements)

- **Access Floor (`IfcSlab` / `FLOOR`, 1):** L-shaped 27000 × 24000 mm footprint with 8400 × 8400 mm NE notch (577.44 m²), 35 mm panel thickness (`Z = -35..0 mm`).
- **Structural Columns (`IfcColumn` / `COLUMN`, 8):** 600 × 600 mm full-height columns (`Z = 0..3050 mm`) on the 7200 × 7200 mm grid offset 150 mm from the 600 mm tile grid (`A=7050, B=14250, C=21450`; `1=7050, 2=14250, 3=21450`; `C3` omitted in notch).
- **Racks (`IfcFurniture` / `USERDEFINED` / `"Rack"`, 94):** Exact bay sequences across Rows A–D (`Y_cl = 3000, 5935, 8400, 11335 mm`; 44 `C1`, 44 `C2`, 2 `N1`, 4 `N2`), common cross-aisle east edge at `X = 12600 mm`, facing rotations about footprint centres (`A/C` South, `B/D` North).
- **CRAH Units (`IfcUnitaryEquipment` / `AIRHANDLER`, 16):** 4 perimeter units (`CRAH-01..04` at `B01, P01, AC01, AQ01`, 1200 × 900 × 2000 mm, facing North) + 12 in-row units (`CRAH-A01..D03`, 600 × 1200/1070 × 2000 mm).
- **PDUs (`IfcElectricDistributionBoard` / `DISTRIBUTIONBOARD`, 4):** `PDU-01..04` at `AN05, AM10, AL14, AO19` (762 × 813 × 1959 mm), front flush with served row.
- **Cold-Aisle Containment `CAC-BC` (8):** 4 roof panels (`IfcPlate`, 1530 mm wide × 55.5 mm thick, `Z = 2000..2055.5 mm`, split by Columns A1/B1 and the cross-aisle) + 4 end doors (`IfcDoor`, 60 × 1530 × 2055.5 mm).
- **Sprinkler Heads (`IfcFireSuppressionTerminal` / `SPRINKLER`, 104):** 94 ceiling heads (`Z_deflector = +3024.6 mm`, 2500 mm typ., 1250 mm from walls, `C2`-adjacent head relocated clear of structure) + 10 in-aisle heads under `CAC-BC` (`Y = 7135 mm`, `Z_deflector = +1890 mm`).

---

### Routing Strategy & Key Verification Results

Per `A-301` Section 1 and `A-602` Diagram 4, the +3050 mm soffit places the ceiling sprinkler deflectors at +3024.6 mm and the 460 mm sprinkler standoff bottom at +2564.6 mm—below the 2600 mm minimum clear height—leaving **no code-compliant overhead pathway zone**. All three services are routed in the permitted **545 mm under-floor pathway zone (`Z = -600..-55 mm`)** across two cleanly separated vertical tiers, using shared hot-aisle headers (`A–B` and `C–D`) and a non-crossing planar `CT-1`/`BW-1` topology:

| Service | IFC Class / Type | Section (mm) | Tier Z (mm) | Segments | Total Length (mm) | Under-Floor / Overhead Split |
|---|---|---|---:|---:|---:|---|
| Telecom Cable Tray (`CT-1`) | `IfcCableCarrierSegment` / `CABLELADDERSEGMENT` | 683 × 127 | -205.0 | 3 | 46,858.5 | 100% under-floor / 0% overhead |
| Power Busway (`BW-1`) | `IfcCableSegment` / `BUSBARSEGMENT` | 128 × 147 | -215.0 | 6 | 46,972.0 | 100% under-floor / 0% overhead |
| Chilled Water Pipe (`CHW-1`) | `IfcPipeSegment` / `RIGIDSEGMENT` | DN100 (114.3 bare / 168.3 ins.) | -480.0 | 8 | 62,469.5 | 100% under-floor / 0% overhead |
| **Total** | | | | **17** | **156,300.0 (156.30 m)** | **100% under-floor / 0% overhead** |

**Gates, Code Compliance & Diagnostics Verified (Independent Recheck + `clashcheck.py --clearance 100`):**
- **Schema Gate:** `IFC4` validated with `express_rules=True` → **0 issues**; length unit = `MILLIMETRE`; 0 non-2D profile points.
- **Clash Gate:** `clashcheck.py output/model.ifc --clearance 100` (with 25.4 mm pipe insulation) → **0 hard clashes**, **0 near-clashes (< 100 mm)** across all 341 elements; also 0 clashes against 168.3 mm ASTM C585 jacket OD and virtual under-floor column extensions (`Z = -600..0 mm`).
- **Connectivity Gate:** **1 connected component** per service reaching the `(0, 12470)` west-wall entry (box distances: `CHW-1` 67.4 mm, `BW-1` 199.5 mm, `CT-1` 220.2 mm). Row coverage within 2500 mm: **96.5%–100.0%** across all 4 rows × 3 services (strict X-projection: **88.5%–100.0%**, all ≥ 80%). Max `CHW-1` distance to any of the 16 CRAHs: **1665.1 mm** in 2D plan (**2227.8 mm** in 3D, all ≤ 2500 mm).
- **Code Compliance:**
  - Minimum headroom (`0..2600 mm`): **0 violations** (100% below finished floor).
  - Under-floor zone (`-600..-55 mm`, ≥ 20 mm below `-35 mm` access floor panel): **0 violations** (`CT-1`/`BW-1` top at `-141.5 mm` → 106.5 mm below panel; `CHW-1` insulated top at `-395.85 mm` → 107.35 mm below `BW-1` and 35.85 mm above `-600 mm` slab).
  - Sprinkler standoff (≥ 460 mm below every deflector): **min vertical clearance 2031.5 mm** (in-aisle) / **3166.1 mm** (ceiling).
  - Tray–busway separation (≥ 300 mm on ≥ 1 axis): **min achieved separation 394.5 mm**.
  - PDU 1800 mm dedicated electrical space above PDUs: **0 violations** (no CHW pipe above or even beneath any PDU; min plan clearance **765.9 mm**).
  - Busway supports (≤ 1500 mm max per `E-101`): **41 `BuswaySupport` pedestals** placed; **max unsupported span = 1314.3 mm**.
  - Service drops / terminations: **48 explicit drop/tap/termination elements** (`16 CableTrayDrop`, `16 BuswayTap`, `16 CHWDrop` matching every CRAH).