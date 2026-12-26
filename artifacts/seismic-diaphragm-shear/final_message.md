The delegated lateral design package for **Continental Divide Data Center — Building B** (Project No. CDDC-2026-004) has been completed, verified against protocol **DAP-2 Rev 1** and an independent from-scratch recheck, and archived to:

* **`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`** (5 files at root, no enclosing folder):
  1. `design_record.json` — machine-readable design specification, as-built piers, resolved conflicts, and reported analysis quantities (LRFD).
  2. `diaphragm_plan.dxf` — E-W and N-S seismic roof diaphragm shear and shear wall load plans in feet on all required layers (`DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`, `OPENING`), including `w_px`, zone unit shears and patterns, wall loads `F_x`, chord/collector/drag strut axial forces, LRFD declaration, and revision block.
  3. `seismic_calculations.xlsx` — formula-driven calculation workbook with sheets `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, and `CHORD_FORCES` covering all 12 load cases `S01`–`S12` (base, future Phase 2, and erection stages).
  4. `constraint_register.xlsx` — 74-row `CONSTRAINT REGISTER` citing only governing Building B project documents and published standards (excluding superseded Parcel 4B / Building A / wind / Rev 1 distractors).
  5. `design_basis.md` — full nine-section design narrative detailing SFRS selection, conflict resolutions, DAP-2 analysis, parapet cantilever anchorage, governing constraints per wall line, cost breakdown, and rejected alternatives.

---

### Key Engineering Results (LRFD)

* **Seismic Basis (2024 IBC / ASCE/SEI 7-22)**:
  * **Risk Category III** ($I_e = 1.25$, OBD-CDDC-B Sec 1.4 & SDC-02 Sec 2; 911 tenant), **Site Class D** ($V_{s,100} = 905\text{ ft/s}$, GEO-2026-071 Sec 4), **$S_{DS} = 0.44$**, **$S_{D1} = 0.24$**, **SDC D** (governed by $S_{D1} = 0.24 \ge 0.20$, Table 11.6-2).
  * **SFRS**: **Intermediate precast shear walls** (`intermediate_precast`, ASCE 7-22 Table 12.2-1 Row A.6 / UFC 3-301-01 Table 3-1) with $R = 4$, $C_d = 4$, tabulated $\Omega_0 = 2.5$ reduced to **$\Omega_{0,\text{collector}} = 2.0$** per Footnote b & Section 12.3.1.1 (bare steel deck on concrete walls). Permitted to $h_n \le 40\text{ ft}$ in SDC D ($h_n = 28.0\text{ ft}$ roof / $31.0\text{ ft}$ parapet).
  * **Base Shear**: $T_a = 0.2434\text{ s}$, $C_s = 0.1375$, $W_{\text{base}} = 2,270.50\text{ kips}$ ($V_{\text{base}} = 312.19\text{ kips}$), $W_{\text{future}} = 2,286.50\text{ kips}$ ($V_{\text{future}} = 314.39\text{ kips}$).
* **As-Built Geometry**: Registered `ScanB_2026-08-07_interior.ply` to `CP_control_points.csv` (RMS residual = $0.0040\text{ ft}$), confirming `RFI-041`, `ERL-2026-08`, and `PCS-014` Rev B: South D-3 = $15.5\text{ ft}$ `[78.0–93.5]`, D-4 = $14.0\text{ ft}$ `[109.5–123.5]`, pier S-P5 = $14.5\text{ ft}$; North L-2 = $16.0\text{ ft}$ spandrel `[154.0–170.0]`; West EY-1 = $44.0\text{ ft}$ `[66.0–110.0]` (79 erected panels across 4 walls).
* **Diaphragm Design (ASCE 7-22 Sections 12.10.1 & 12.10.2, DAP-2 Envelope)**:
  * Stage A verified to 5 significant figures against DAP-2 Appendix A VP-1 ($k_{\text{seg}} = 1,279.40\text{ kip/in}$ jointed / $769.20\text{ kip/in}$ isolated).
  * Base diaphragm forces: E-W $w_{px} = 1,446.79\text{ kips}$, $F_{px} = 198.93\text{ kips}$ ($1,105.18\text{ plf}$ over $180\text{ ft}$); N-S $w_{px} = 1,652.71\text{ kips}$, $F_{px} = 227.25\text{ kips}$ ($946.87\text{ plf}$ over $240\text{ ft}$).
  * **Deck Attachment Zones** (LRFD $\phi = 0.60$, BDS-2026-DT Table 4): `P5` on `Z1, Z9`; `P4` on `Z2, Z3, Z4, Z5, Z6, Z8, Z10, Z12`; `P3` on `Z11`; `P2` on `Z7`. Max zone shear D/C across all 24 shown + unseen cases = **0.949** (`Z4`).
  * **Chords, Collectors & Drag Struts**: Continuous `C1` (`L4x4x3/8`, $\phi P_n = 92.66\text{ kips}$) on all 20 scheduled lines (max chord = $56.1\text{ kips}$, D/C = 0.606; max amplified collector $2.0E = 32.1\text{ kips}$, D/C = 0.346).
  * **Deflection & Drift (Semi-Rigid)**: Max amplified diaphragm + wall deflection $C_d\delta/I_e = \mathbf{3.513\text{ in}}$ (final), $\mathbf{3.684\text{ in}}$ (erection S12), and $\mathbf{3.908\text{ in}}$ (unseen erection 100/30) — all $< 4.00\text{ in}$ limit; max story drift = $0.184\text{ in} \ll 5.04\text{ in}$.
* **Precast Wall Connections, Parapet Transfer & Wall Anchorage**:
  * Isolated panel piers (`JC0`, 0 joint connectors) with `BA2` base tie-downs ($\phi T_n = 66.0\text{ kips}$) on all four walls (max 24-case D/C: S = 0.840, N = 0.511, W = 0.758, E = 0.650).
  * Parapet cantilever lever action (FEMA P-2192-V1 Sec 7.6.1 Step 1): $h_{\text{trib}} = 31^2/(2\times 28) = 17.1607\text{ ft}$, parapet transfer = **$316.07\text{ plf}$**. Out-of-plane anchorage $k_a = 2.0$ both axes (UFC 3-301-01 Fig 3-1); minimum floor $0.2 k_a I_e = 0.500$ governs over $0.4 S_{DS} k_a I_e = 0.440$, giving $F_p = \mathbf{858.04\text{ plf}}$. **`WA1` @ 6'-0" o.c.** ($\phi T_n = 7.05\text{ kips}$ vs $5.15\text{ kips}$ demand, D/C = 0.730) with $30\text{ ft} \times 30\text{ ft}$ subdiaphragms ($L/D = 1.00 \le 2.5$).
  * Erection bracing: **12.0 kip** raking braces @ **20.0 ft** o.c. (ERC-07 Sec 2 / 29 CFR 1926.704(a)).
* **Installed Cost vs. Budget (PROC-114 Rev 2)**: **$330,911.36** vs. **$395,000.00** hard capital cap (**$64,088.64 / 16.2% under budget**).