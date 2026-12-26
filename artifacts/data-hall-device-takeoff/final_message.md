### Deliverable Produced

- **Archive**: `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`
  - `takeoff.csv` — 17 scheduled type marks from `E-001`/`E-002` (`14` active marks totaling **202** devices; `3` unused legend entries `R7`, `R8`, `F6` at quantity `0`)
  - `locations.csv` — aggregated location matrix (`sheet, type_mark, grid_bay, condition, count`) across `E-201`–`E-204`, `E-211`, and `E-231`–`E-233`, reconciling exactly with `takeoff.csv` and `bom.csv`
  - `bom.csv` — priced bill of materials containing **73 attribution rows** (work required per `(type_mark, condition)` pair) and **16 purchase rows** (`(PURCHASE)` / `(STOCK)` with 5% Owner spare stock rounded up to whole cartons)
  - `register.csv` — all **23 clauses** (`E-01` through `E-22`, including `E-04b`, all 14 hard clauses satisfied) mapped to governing project documents and clauses
  - `basis.md` — full basis of estimate covering conventions `C1`–`C9`, sheet sources, revision and `ADD-02` governance, unresolved symbols, condition splits, assembly selections, mounting heights, while-in-use hood note, spare-stock/carton method, and basket total

---

### Key Results Summary

#### 1. Device Takeoff (`takeoff.csv`) — **202 Devices Total**
| Type Mark | Qty | Basis / Sheets |
|---|---:|---|
| `R1` | 51 | `E-201`: 7 (11 drawn − 4 deleted by `ADD-02`), `E-202`: 14, `E-203`: 4, `E-204`: 4, `E-231`: 9, `E-232`: 7, `E-233`: 6 |
| `R2` | 8 | `E-201`: 2 (added by `ADD-02` at 1st & 2nd deleted `R1` positions from south), `E-232`: 3, `E-233`: 3 |
| `R3` | 8 | `E-231`: 3, `E-232`: 3, `E-233`: 2 |
| `R4` | 6 | `E-202`: 4, `E-233`: 2 |
| `R5` | 7 | `E-201`: 5 (4 drawn in `VEST` + 1 Keynote 1 for `CRAH-02`), `E-202`: 2 (Keynote 1 for `CRAH-03`, `CRAH-04`; `CRAH-01` already served within 1.44 m by drawn `R5`) |
| `R6` | 4 | `E-201`: 1, `E-203`: 1, `E-231`: 1, `E-233`: 1 |
| `R7`, `R8`, `F6` | 0 | Unused legend entries on `E-001` (Convention C4 / Clause E-03) |
| `J1` | 38 | `E-201`: 11, `E-202`: 7, `E-203`: 7, `E-204`: 8, `E-231`: 4, `E-232`: 1 |
| `P1` | 7 | `E-201`: 1, `E-202`: 1, `E-203`: 1, `E-231`: 2, `E-232`: 1, `E-233`: 1 |
| `F1` | 2 | `E-211`: 2 (`E-211` Keynote 2 census of enclosed support rooms on `A-102`: `ELEC`, `VEST`) |
| `F2` | 4 | `E-211`: 1, `E-231`: 2, `E-233`: 1 |
| `F3` | 4 | `E-211`: 3 (2 drawn at `D-01`, `D-02` + 1 Keynote 1 un-drawn at exit door `D-04`), `E-233`: 1 (`D-05`) |
| `F4` | 6 | `E-211`: 6 |
| `F5` | 30 | `E-211`: 25, `E-232`: 2, `E-233`: 3 |
| `D1` | 27 | `E-211`: 25, `E-231`: 1 (`CRAH-01`), `E-232`: 1 (`CRAH-04`); installation/wiring/interlock only under Div 26 (`INS-DUCT-DET`) |

#### 2. Governing Issues, Unresolved Symbols, and Scope Notes
- **Governing Issue (`C6` / `E-07`)**: `ADD-02` dated **2026-08-07** postdates Revision 2 (**2026-07-27**) on all drawings and governs ITEM 02-1 in `E-201` Grid Bay `A1` (−4 `R1`, +2 `R2` in `DRY-MASONRY`).
- **Unresolved Symbols (`C3` / `E-04`, `E-04b`)**: Two square-enclosing-diamond symbols not in the `E-001` legend appear on **`E-232`** (Enlarged Plan `PDU GALLERY — 2 OF 7`, Grid Bay **`A4`**) and **`E-233`** (Enlarged Plan `PDU GALLERY — 6 OF 7`, Grid Bay **`C4`**). Both carry zero quantity everywhere and are documented in `basis.md`.
- **While-in-Use Extra-Duty Hood (`E-13`)**: Required by Spec `26 20 00` 2.3 and `UFGS 26 20 00` 2.12.2 for all `DAMP` receptacles (`R1` [3], `R3` [1], `R5` [7]); not carried in `device_catalogue_2026.md`, so no BOM line is included and the requirement is explicitly stated in `basis.md`.

#### 3. Pricing Summary (`bom.csv`)
- **Basket Total (Work Required — Sum of 73 Attribution Rows)**: **$13,516.34**
- **Total Purchase Value (16 `(PURCHASE)` / `(STOCK)` Rows with 5% Spare Stock & Whole-Carton Rounding)**: **$15,392.06**
- Independent from-scratch recheck (`/tmp/recheck.py`) confirmed **0 differences** across all 202 device counts, sheet/condition reconciliations, unit-price required-quantity bands, extended prices, spare stock, whole-carton multiples, and all 23 graded clauses.