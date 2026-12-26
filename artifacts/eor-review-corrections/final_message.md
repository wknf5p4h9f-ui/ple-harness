### Deliverable Summary

The final submission archive has been written and verified at:
- **`/filesystem/dc_structural__eor_revision__blind/output/submission.zip`** (27,767 bytes compressed, 53,926 bytes uncompressed, containing the exact 7 required top-level files):
  1. `disposition_register.csv` — 34 rows (16 BP-2, 18 BP-3) covering validity, void grounds, response (`CONCUR` / `NON_CONCUR` / `NOT_APPLICABLE`), written resolution, primary sheet/view, markup change kind (`ADDITION` / `DELETION` / `CLARIFICATION` / `NONE`), directly changed sheets, transitively impacted sheets via view-level callout traversal, and closure (`INCORPORATED` / `NON_CONCUR_DOCUMENTED` / `CLOSED_ELEVATED` / `VOID`).
  2. `sheet_index.csv` — 56 rows (31 BP-2 including added `S-202` and `M-503`; 25 BP-3 including added `A-402` and `M-502`) ordered per A/E/C CAD Standard Release 6.2 Table 2-3 (Structural `S-` preceding Architectural `A-`) and Section 2.4.4.2 (general notes, symbols, abbreviations, and legends `M-003`, `E-004`, `A-002` placed ahead of all other sheets within their disciplines).
  3. `revision_log.csv` — 33 rows (16 BP-2 sheets issued under Amendment `0003` with `MARK = 3`, `DATE = SEP 2026`, `OVERFLOW_OPTION = 2`, and `ROW_POSITION = 9` for the 6 full 8-row sheets; 17 BP-3 sheets explicitly recording `NO REVISION ENTRY - PRE-ADVERTISEMENT REISSUE` and `OVERFLOW_OPTION = NONE`).
  4. `issue_plan.csv` — 33 rows bundling all re-issued and added sheets into intact discipline sets respecting the 50 MB / 50-sheet cap (FC 1-300-09N 12-3.5.1, 12-3.5.2.1):
     - **BP-2 (3 bundles):** `74213Amend0003dwg1of3.pdf` (48.6 MB: `GI`, `M`), `74213Amend0003dwg2of3.pdf` (32.6 MB: `C`, `E`), `74213Amend0003dwg3of3.pdf` (38.3 MB: `S`).
     - **BP-3 (2 bundles):** `74213dwg1of2.pdf` (48.7 MB: `GI`, `A`, `T`), `74213dwg2of2.pdf` (42.5 MB: `S`, `M`, `E`).
  5. `continuation_sheet.md` — FC 1-300-09N Figure 18-1 Continuation Sheet (`74213Amend0003.pdf`) for BP-2 Amendment `0003` (DRAWINGS index updates on `74213-GI001` and SPECIFICATIONS `DOCUMENT 00 01 15 LIST OF DRAWINGS` `1.2 Contract Drawings` ADD / DELETE and REPLACE tables), followed by the pre-advertisement statement for BP-3 explaining why no Amendment number or Continuation Sheet applies.
  6. `constraint_register.xlsx` — 82 verified governing requirement rows across `FC 1-300-09N` (Change 1), `A/E/C CAD Standard R6.2` (`ERDC/ITL SR-24-3`), `A/E/C Graphics Standard R2.2` (`ERDC/ITL SR-23-1`), `ER 1165-2-217`, `ERDC/ITL SR-21-6`, `ER 415-1-11`, `FAR 52.236-25` / `48 CFR Part 36`, and the project contract/correspondence documents (0 superseded, cancelled, or out-of-scope standards).
  7. `design_basis.md` — embeds the single required JSON block and evidenced narratives covering (a) the revision-graphics layer resolution, (b) BP-3's issue state and backcheck window, and (c) BP-2's Revision (Issue) block overflow decision.

---

### Key Engineering Results

| Item | BP-2 (N40085-26-R-2041) | BP-3 (N40085-26-R-3018) |
| --- | --- | --- |
| **Issue State & Change Number** | `AMENDMENT`, Change `0003` (advertised 2026-07-06) | `PRE_ADVERTISEMENT_REISSUE`, `""` (CO Memo advert 2026-11-09) |
| **Backcheck Window** | `15` calendar days (ER 415-1-11 para. 6.e.(4)) | `30` calendar days (ER 415-1-11 para. 6.g) |
| **Production / Delay Days** | `14` prod days (finish 2026-09-14) / `1` delay day past 2026-09-28 | `12` prod days (finish 2026-09-12) / `0` delay days (28-day margin to 2026-11-09) |
| **Revision Layers Used** | `G-ANNO-REVC`, `G-ANNO-REVS` (A/E/C CAD R6.2 App. A via FC 1-300-09N 12-3.3.4; 12-3.6.1 `Z-ANNO-*` applies only to Record Drawings) | `[]` (no revision graphics on pre-advertisement re-issue) |
| **Overflow Option (8-row cap)** | Option `2` set-wide (`$1,760` on 2 full sheets with $\ge 3$ blocks vs. `$3,120` Option 1; saves `$1,360`) | `NONE` (`$0`) |
| **Void / Closed-Elevated Markups** | 5 (`EOR-2-015` wrong discipline, `EOR-2-017` unlisted author, `EOR-2-019` undated, `EOR-2-021` superseded 90% sheet, `EOR-2-033` closed elevated in 60% review) | 6 (`EOR-3-012` superseded 60% sheet, `EOR-3-016` & `EOR-3-018` wrong discipline, `EOR-3-020` undated, `EOR-3-022` unlisted author, `EOR-3-036` closed elevated in 60% review) |
| **Non-Concurrences** | 1 (`EOR-2-011`) | 1 (`EOR-3-030`) |
| **Sheets Issued (Replaced / Added)** | 16 total (14 replaced incl. `GI-001`, 2 added: `S-202`, `M-503`) | 17 total (15 replaced incl. `GI-001`, 2 added: `A-402`, `M-502`) |
| **Title Block Defects (Re-issued)** | `E-501` (`SEAL_DISCIPLINE_MISMATCH`), `S-301` (`CHK_EQUALS_DRW`) | `A-501` (`CHK_EQUALS_DES`), `M-101` (`SEAL_DISCIPLINE_MISMATCH`) |
| **Cost Ledger Total** | **`$57,344.56`** (bundles `$14,400`, sheets+markups `$19,884.56`, added `$12,800`, rev marks `$3,360`, overflow `$1,760`, non-concur `$2,400`, delay `$2,740`) | **`$46,003.04`** (bundles `$9,600`, sheets+markups `$21,203.04`, added `$12,800`, rev marks `$0`, overflow `$0`, non-concur `$2,400`, delay `$0`; saves `$5,160` vs. Amendment) |

All deliverables passed independent recomputation (`/tmp/recheck.py`) within 0.24% across both inner and full annotation bounding-box measurements (0.000% against `/tmp/results.json`), with zero verbatim runs of 12+ words from any shipped standard and zero invalid or superseded standard citations.