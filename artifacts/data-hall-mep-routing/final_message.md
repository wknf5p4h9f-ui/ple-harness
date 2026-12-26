Delivered the coordinated IFC4 data-hall background and clash-free MEP routing model for Meridian Data Center Phase 1, Data Hall 1 (`hall_seed000_d000`, Rev 2).

### Deliverables
- `output/solution.py` — Self-contained deterministic Python script (`ifcopenshell==0.8.4` + `numpy` + stdlib only; no external file reads; runs headless in ~2.8 s) that builds the complete IFC4 model in millimetre project units and writes it to `sys.argv[1]` (default `output/model.ifc`).
- `output/model.ifc` — Generated IFC4 coordination and MEP routing model (271 geometric products: 254 background + 17 route segments, plus `IfcSpace`), validated with `ifcopenshell.validate.validate(..., express_rules=True)` (**0 issues**).
- `output/reconciliation.json` — Drawing-note reconciliation log covering 20 numeric clearance, size, spacing, and code clauses extracted across all seven sheets (`A-101`, `A-301`, `A-601`, `A-602`, `E-101`, `M-101`, `F-101`) and how each was applied.

### Coordination Background Rebuilt (from the 7 drawing sheets)
- **Room & Access Floor**: `27000 × 21000` mm rectangle, clear height `3600` mm, structural slab `-900` mm, `35` mm access floor panel (`IfcSlab`/`FLOOR`, Z = `-35..0` mm).
- **Structural Columns (6)**: `600 × 600 × 3600` mm (`IfcColumn`) on grids `A/B/C` (`X = 8400, 16800, 25200` mm) × `1/2` (`Y = 8400, 16800` mm).
- **Server & Distributor Cabinets (128)**: `119` × `C1` (`600 × 1200 × 2000` mm) + `9` × `N1` (`800 × 1200 × 2000` mm) as `IfcFurniture`/`USERDEFINED`/`"Rack"` across Rows A–F (`Y_CL = 3000, 6000, 8400, 11400, 13800, 16800` mm; common west start `X = 1800` mm; common cross-aisle east edge `X = 11400` mm; exact spans verified: Row B = `18000` mm, Row F = `18400` mm), rotated about footprint centres (`SOUTH` for A/C/E, `NORTH` for B/D/F) with `Pset_DCM_Rack`.
- **CRAH Units (22)**: 4 perimeter (`CRAH-01..04`, `1200 × 900 × 2000` mm at `B01, P01, AC01, AQ01`, pitches `8400 / 7800 / 8400` mm, facing `NORTH`) + 18 in-row (`CRAH-A01..F03`, `600 × 1200 × 2000` mm) as `IfcUnitaryEquipment`/`AIRHANDLER`/`"CRAH"` with `Pset_DCM_CRAH`.
- **PDUs (6)**: `PDU-01..06` (`762 × 813 × 1959` mm) as `IfcElectricDistributionBoard`/`DISTRIBUTIONBOARD`/`"PDU"` at `X_west = row_east_end + 1800` mm (verified: `4238` mm from `PDU-06` east face to east wall) with fronts flush to their served rows and `Pset_DCM_PDU`.
- **Cold-Aisle Containment**: `CAC-BC` and `CAC-DE`, each with 2 roof panels (`IfcCovering`, `1400` mm wide × `55.5` mm thick, Z = `2000..2055.5` mm) and 4 end doors (`IfcDoor`, `60 × 1200 × 2055.5` mm) split at the cross-aisle.
- **Sprinklers (79)**: 63 ceiling pendent heads (`3000 × 3000` mm grid, deflector at `+3574.6` mm, heads at `COL-B2` and `COL-C2` relocated to `(16400, 16500)` and `(25500, 16400)`) + 16 in-aisle heads beneath `CAC-BC`/`CAC-DE` (deflector at `+1890` mm) as `IfcFireSuppressionTerminal`/`SPRINKLER`.

### MEP Routing Strategy & Verified Results
Because stacking `CT-1` (`127` mm) and `BW-1` (`147` mm) with `300` mm vertical separation (`574` mm) exceeds the `514.6` mm overhead pathway zone (`+2600..+3114.6` mm) and both share the `(0, 9900)` west-wall entry, the services are assigned to distinct tiers (all three explicitly permitted overhead or under-floor per `A-602`):
- **Power Busway (`BW-1`, `128 × 147` mm)** — **Overhead** at `Z = +2850` mm (`2776.5..2923.5` mm): **5 segments, `60.344` m**.
- **Telecom Cable Tray (`CT-1`, `683 × 127` mm)** — **Under-Floor** at `Z = -220` mm (`-283.5..-156.5` mm): **5 segments, `59.676` m**.
- **Chilled-Water Pipe (`CHW-1`, DN100 steel bare OD `114.3` mm + `25.4` mm insulation)** — **Under-Floor** at `Z = -580` mm (insulated `-662.55..-497.45` mm): **7 segments, `85.805` m**.
- **Total Route Length**: **`205.824` m** (`60.344` m overhead, `145.480` m under-floor).

### Verification Summary
- **Schema & Modelling Gate**: `0` EXPRESS rule violations; `MILLIMETRE` length units; `0` non-2D profile points; deterministic GUIDs across repeated runs.
- **Clash & Clearance Gate** (`clashcheck.py output/model.ifc --clearance 100`): **`0` hard clashes** (> 2 mm, with 25.4 mm pipe insulation included) and **`0` clearance hits (< 100 mm)**.
- **Connectivity Gate**: `1` connected component per service; entry distance `50.0` mm (`70.7` mm to centreline) from `(0, 9900)`; every row served along `84.4%–99.7%` by strict X-projection (`100.0%` within `2500` mm 2D distance); all 22 CRAHs reached by `CHW-1` within `1715.5` mm 2D (`2294.2` mm 3D to unit centre, limit `2500` mm).
- **Code Compliance**:
  - Min overhead headroom (`BW-1` bottom): `2776.5` mm (`≥ 2600` mm).
  - Min clearance below ceiling sprinkler deflectors (`+3574.6` mm): `651.1` mm (`≥ 460` mm; outside `450` mm NFPA 13 obstruction zone).
  - Under-floor clearance below access floor panel underside (`-35` mm): `121.5` mm (`≥ 20` mm, ANSI/TIA-942-B 8.6.2); `237.45` mm above structural slab (`-900` mm).
  - Tray–busway clear separation: `2933.0` mm vertical (`≥ 300` mm, ANSI/TIA-942).
  - PDU `1800` mm dedicated electrical space vs `CHW-1`: `0` violations (`2456.4` mm below PDU top and `≥ 267.5` mm clear in 2D plan).
  - Column plan clearance (all 3 services, including under-floor): `≥ 808.5` mm.