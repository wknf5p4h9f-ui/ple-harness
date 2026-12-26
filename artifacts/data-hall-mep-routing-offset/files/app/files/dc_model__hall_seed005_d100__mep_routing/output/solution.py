"""Self-contained IFC4 BIM coordinator model script for Data Hall 1 (hall_seed005_d100).

Builds the complete coordination background (access floor, 8 structural columns,
94 racks, 16 CRAHs, 4 PDUs, CAC-BC containment roofs & end doors, 104 sprinkler
heads) plus the clash-free, code-compliant routed MEP networks (CT-1 telecom
cable tray, BW-1 power busway, CHW-1 chilled-water pipe), busway supports, and
service drops/terminations, with full Pset_DCM_* property sets.

Usage:
    python3 output/solution.py [OUT_PATH]
"""
import math
import os
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.api

DEFAULT_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.ifc")
OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT

# ============================================================================
# BAKED DRAWING LITERALS (Meridian Data Center Phase 1, Data Hall 1, Rev 2)
# All linear coordinates and dimensions in millimetres (mm).
# ============================================================================

ROOM_POLY = [(0.0, 0.0), (27000.0, 0.0), (27000.0, 15600.0), (18600.0, 15600.0), (18600.0, 24000.0), (0.0, 24000.0)]

COLUMNS = [{'tag': 'COL-A1', 'gx': 'A', 'gy': '1', 'cx': 7050.0, 'cy': 7050.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-A2', 'gx': 'A', 'gy': '2', 'cx': 7050.0, 'cy': 14250.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-A3', 'gx': 'A', 'gy': '3', 'cx': 7050.0, 'cy': 21450.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-B1', 'gx': 'B', 'gy': '1', 'cx': 14250.0, 'cy': 7050.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-B2', 'gx': 'B', 'gy': '2', 'cx': 14250.0, 'cy': 14250.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-B3', 'gx': 'B', 'gy': '3', 'cx': 14250.0, 'cy': 21450.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-C1', 'gx': 'C', 'gy': '1', 'cx': 21450.0, 'cy': 7050.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}, {'tag': 'COL-C2', 'gx': 'C', 'gy': '2', 'cx': 21450.0, 'cy': 14250.0, 'w': 600.0, 'd': 600.0, 'h': 3050.0}]

RACKS = [{'tag': 'RACK-A01', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 2100.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'D05'}, {'tag': 'RACK-A02', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 2700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'E05'}, {'tag': 'RACK-A03', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 3300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'F05'}, {'tag': 'RACK-A04', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 3900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'G05'}, {'tag': 'RACK-A05', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 5100.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'I05'}, {'tag': 'RACK-A06', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 5700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'J05'}, {'tag': 'RACK-A07', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 6300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'K05'}, {'tag': 'RACK-A08', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 6900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'L05'}, {'tag': 'RACK-A09', 'row': 'A', 'ctype': 'N1', 'role': 'Distributor', 'cx': 7600.0, 'cy': 3000.0, 'w': 800.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'M05'}, {'tag': 'RACK-A10', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 8300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'N05'}, {'tag': 'RACK-A11', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 8900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'O05'}, {'tag': 'RACK-A12', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 9500.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'P05'}, {'tag': 'RACK-A13', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 10100.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Q05'}, {'tag': 'RACK-A14', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 12900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'V05'}, {'tag': 'RACK-A15', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 13500.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'W05'}, {'tag': 'RACK-A16', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 14100.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'X05'}, {'tag': 'RACK-A17', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 14700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Y05'}, {'tag': 'RACK-A18', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 15300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Z05'}, {'tag': 'RACK-A19', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 15900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AA05'}, {'tag': 'RACK-A20', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 16500.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AB05'}, {'tag': 'RACK-A21', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 18300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AE05'}, {'tag': 'RACK-A22', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 18900.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AF05'}, {'tag': 'RACK-A23', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 19500.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AG05'}, {'tag': 'RACK-A24', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 20100.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AH05'}, {'tag': 'RACK-A25', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 20700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AI05'}, {'tag': 'RACK-A26', 'row': 'A', 'ctype': 'C1', 'role': 'Server', 'cx': 21300.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AJ05'}, {'tag': 'RACK-B01', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 2100.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'D10'}, {'tag': 'RACK-B02', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 2700.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'E10'}, {'tag': 'RACK-B03', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 3300.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'F10'}, {'tag': 'RACK-B04', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 3900.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'G10'}, {'tag': 'RACK-B05', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 5100.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'I10'}, {'tag': 'RACK-B06', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 5700.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'J10'}, {'tag': 'RACK-B07', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 6300.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'K10'}, {'tag': 'RACK-B08', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 8100.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'N10'}, {'tag': 'RACK-B09', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 8700.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'O10'}, {'tag': 'RACK-B10', 'row': 'B', 'ctype': 'N2', 'role': 'Distributor', 'cx': 9400.0, 'cy': 5935.0, 'w': 800.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'P10'}, {'tag': 'RACK-B11', 'row': 'B', 'ctype': 'N2', 'role': 'Distributor', 'cx': 10200.0, 'cy': 5935.0, 'w': 800.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'Q10'}, {'tag': 'RACK-B12', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 12900.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'V10'}, {'tag': 'RACK-B13', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 13500.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'W10'}, {'tag': 'RACK-B14', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 15300.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'Z10'}, {'tag': 'RACK-B15', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 15900.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AA10'}, {'tag': 'RACK-B16', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 16500.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AB10'}, {'tag': 'RACK-B17', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 18300.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AE10'}, {'tag': 'RACK-B18', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 18900.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AF10'}, {'tag': 'RACK-B19', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 19500.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AG10'}, {'tag': 'RACK-B20', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 20100.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AH10'}, {'tag': 'RACK-B21', 'row': 'B', 'ctype': 'C2', 'role': 'Server', 'cx': 20700.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AI10'}, {'tag': 'RACK-C01', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 2100.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'D14'}, {'tag': 'RACK-C02', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 2700.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'E14'}, {'tag': 'RACK-C03', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 3300.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'F14'}, {'tag': 'RACK-C04', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 3900.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'G14'}, {'tag': 'RACK-C05', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 5100.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'I14'}, {'tag': 'RACK-C06', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 5700.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'J14'}, {'tag': 'RACK-C07', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 6300.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'K14'}, {'tag': 'RACK-C08', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 8100.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'N14'}, {'tag': 'RACK-C09', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 8700.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'O14'}, {'tag': 'RACK-C10', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 9900.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Q14'}, {'tag': 'RACK-C11', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 10500.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'R14'}, {'tag': 'RACK-C12', 'row': 'C', 'ctype': 'N1', 'role': 'Distributor', 'cx': 13000.0, 'cy': 8400.0, 'w': 800.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'V14'}, {'tag': 'RACK-C13', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 14900.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Y14'}, {'tag': 'RACK-C14', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 15500.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'Z14'}, {'tag': 'RACK-C15', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 16100.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AA14'}, {'tag': 'RACK-C16', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 16700.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AB14'}, {'tag': 'RACK-C17', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 18500.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AE14'}, {'tag': 'RACK-C18', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 19100.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AF14'}, {'tag': 'RACK-C19', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 19700.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AG14'}, {'tag': 'RACK-C20', 'row': 'C', 'ctype': 'C1', 'role': 'Server', 'cx': 20300.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AH14'}, {'tag': 'RACK-D01', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 2100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'D19'}, {'tag': 'RACK-D02', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 2700.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'E19'}, {'tag': 'RACK-D03', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 3300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'F19'}, {'tag': 'RACK-D04', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 3900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'G19'}, {'tag': 'RACK-D05', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 4500.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'H19'}, {'tag': 'RACK-D06', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 5700.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'J19'}, {'tag': 'RACK-D07', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 6300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'K19'}, {'tag': 'RACK-D08', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 6900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'L19'}, {'tag': 'RACK-D09', 'row': 'D', 'ctype': 'N2', 'role': 'Distributor', 'cx': 7600.0, 'cy': 11335.0, 'w': 800.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'M19'}, {'tag': 'RACK-D10', 'row': 'D', 'ctype': 'N2', 'role': 'Distributor', 'cx': 8400.0, 'cy': 11335.0, 'w': 800.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'N19'}, {'tag': 'RACK-D11', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 9100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'O19'}, {'tag': 'RACK-D12', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 9700.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'P19'}, {'tag': 'RACK-D13', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 10300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'Q19'}, {'tag': 'RACK-D14', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 12900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'V19'}, {'tag': 'RACK-D15', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 13500.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'W19'}, {'tag': 'RACK-D16', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 14100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'X19'}, {'tag': 'RACK-D17', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 14700.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'Y19'}, {'tag': 'RACK-D18', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 15300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'Z19'}, {'tag': 'RACK-D19', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 15900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AA19'}, {'tag': 'RACK-D20', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 16500.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AB19'}, {'tag': 'RACK-D21', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 17100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AC19'}, {'tag': 'RACK-D22', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 18900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AF19'}, {'tag': 'RACK-D23', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 19500.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AG19'}, {'tag': 'RACK-D24', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 20100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AH19'}, {'tag': 'RACK-D25', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 20700.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AI19'}, {'tag': 'RACK-D26', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 21300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AJ19'}, {'tag': 'RACK-D27', 'row': 'D', 'ctype': 'C2', 'role': 'Server', 'cx': 21900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AK19'}]

CRAHS = [{'tag': 'CRAH-01', 'crah_type': 'Perimeter', 'row': 'Perimeter', 'cx': 1200.0, 'cy': 450.0, 'w': 1200.0, 'd': 900.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'B01', 'capacity_kw': 100.0, 'airflow_m3h': 20000.0, 'pipe_dn': 'DN100'}, {'tag': 'CRAH-02', 'crah_type': 'Perimeter', 'row': 'Perimeter', 'cx': 9600.0, 'cy': 450.0, 'w': 1200.0, 'd': 900.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'P01', 'capacity_kw': 100.0, 'airflow_m3h': 20000.0, 'pipe_dn': 'DN100'}, {'tag': 'CRAH-03', 'crah_type': 'Perimeter', 'row': 'Perimeter', 'cx': 17400.0, 'cy': 450.0, 'w': 1200.0, 'd': 900.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AC01', 'capacity_kw': 100.0, 'airflow_m3h': 20000.0, 'pipe_dn': 'DN100'}, {'tag': 'CRAH-04', 'crah_type': 'Perimeter', 'row': 'Perimeter', 'cx': 25800.0, 'cy': 450.0, 'w': 1200.0, 'd': 900.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AQ01', 'capacity_kw': 100.0, 'airflow_m3h': 20000.0, 'pipe_dn': 'DN100'}, {'tag': 'CRAH-A01', 'crah_type': 'InRow', 'row': 'A', 'cx': 4500.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'H05', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-A02', 'crah_type': 'InRow', 'row': 'A', 'cx': 10700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'R05', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-A03', 'crah_type': 'InRow', 'row': 'A', 'cx': 17700.0, 'cy': 3000.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AD05', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-B01', 'crah_type': 'InRow', 'row': 'B', 'cx': 4500.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'H10', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-B02', 'crah_type': 'InRow', 'row': 'B', 'cx': 10900.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'R10', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-B03', 'crah_type': 'InRow', 'row': 'B', 'cx': 17100.0, 'cy': 5935.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AC10', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-C01', 'crah_type': 'InRow', 'row': 'C', 'cx': 4500.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'H14', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-C02', 'crah_type': 'InRow', 'row': 'C', 'cx': 9300.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'P14', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-C03', 'crah_type': 'InRow', 'row': 'C', 'cx': 17900.0, 'cy': 8400.0, 'w': 600.0, 'd': 1200.0, 'h': 2000.0, 'facing': 'SOUTH', 'tile': 'AD14', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-D01', 'crah_type': 'InRow', 'row': 'D', 'cx': 5100.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'I19', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-D02', 'crah_type': 'InRow', 'row': 'D', 'cx': 10900.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'R19', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}, {'tag': 'CRAH-D03', 'crah_type': 'InRow', 'row': 'D', 'cx': 18300.0, 'cy': 11335.0, 'w': 600.0, 'd': 1070.0, 'h': 2000.0, 'facing': 'NORTH', 'tile': 'AE19', 'capacity_kw': 50.0, 'airflow_m3h': 9000.0, 'pipe_dn': 'DN50'}]

PDUS = [{'tag': 'PDU-01', 'row': 'A', 'cx': 23781.0, 'cy': 2806.5, 'w': 762.0, 'd': 813.0, 'h': 1959.0, 'facing': 'SOUTH', 'tile': 'AN05', 'rating_kva': 225.0}, {'tag': 'PDU-02', 'row': 'B', 'cx': 23181.0, 'cy': 6063.5, 'w': 762.0, 'd': 813.0, 'h': 1959.0, 'facing': 'NORTH', 'tile': 'AM10', 'rating_kva': 225.0}, {'tag': 'PDU-03', 'row': 'C', 'cx': 22781.0, 'cy': 8206.5, 'w': 762.0, 'd': 813.0, 'h': 1959.0, 'facing': 'SOUTH', 'tile': 'AL14', 'rating_kva': 225.0}, {'tag': 'PDU-04', 'row': 'D', 'cx': 24381.0, 'cy': 11463.5, 'w': 762.0, 'd': 813.0, 'h': 1959.0, 'facing': 'NORTH', 'tile': 'AO19', 'rating_kva': 225.0}]

CAC_ROOFS = [{'tag': 'CAC-BC-ROOF-01', 'x0': 1800.0, 'x1': 6750.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 2000.0, 'z1': 2055.5}, {'tag': 'CAC-BC-ROOF-02', 'x0': 7350.0, 'x1': 11200.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 2000.0, 'z1': 2055.5}, {'tag': 'CAC-BC-ROOF-03', 'x0': 12600.0, 'x1': 13950.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 2000.0, 'z1': 2055.5}, {'tag': 'CAC-BC-ROOF-04', 'x0': 14550.0, 'x1': 21000.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 2000.0, 'z1': 2055.5}]

CAC_DOORS = [{'tag': 'CAC-BC-DOOR-01', 'x0': 1740.0, 'x1': 1800.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 0.0, 'z1': 2055.5}, {'tag': 'CAC-BC-DOOR-02', 'x0': 11200.0, 'x1': 11260.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 0.0, 'z1': 2055.5}, {'tag': 'CAC-BC-DOOR-03', 'x0': 12540.0, 'x1': 12600.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 0.0, 'z1': 2055.5}, {'tag': 'CAC-BC-DOOR-04', 'x0': 21000.0, 'x1': 21060.0, 'y0': 6370.0, 'y1': 7900.0, 'z0': 0.0, 'z1': 2055.5}]

SPRINKLERS = [{'tag': 'SPK-C001', 'stype': 'Ceiling', 'x': 1250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C002', 'stype': 'Ceiling', 'x': 3750.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C003', 'stype': 'Ceiling', 'x': 6250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C004', 'stype': 'Ceiling', 'x': 8750.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C005', 'stype': 'Ceiling', 'x': 11250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C006', 'stype': 'Ceiling', 'x': 13750.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C007', 'stype': 'Ceiling', 'x': 16250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C008', 'stype': 'Ceiling', 'x': 18750.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C009', 'stype': 'Ceiling', 'x': 21250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C010', 'stype': 'Ceiling', 'x': 23750.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C011', 'stype': 'Ceiling', 'x': 26250.0, 'y': 1250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C012', 'stype': 'Ceiling', 'x': 1250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C013', 'stype': 'Ceiling', 'x': 3750.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C014', 'stype': 'Ceiling', 'x': 6250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C015', 'stype': 'Ceiling', 'x': 8750.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C016', 'stype': 'Ceiling', 'x': 11250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C017', 'stype': 'Ceiling', 'x': 13750.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C018', 'stype': 'Ceiling', 'x': 16250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C019', 'stype': 'Ceiling', 'x': 18750.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C020', 'stype': 'Ceiling', 'x': 21250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C021', 'stype': 'Ceiling', 'x': 23750.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C022', 'stype': 'Ceiling', 'x': 26250.0, 'y': 3750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C023', 'stype': 'Ceiling', 'x': 1250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C024', 'stype': 'Ceiling', 'x': 3750.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C025', 'stype': 'Ceiling', 'x': 6250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C026', 'stype': 'Ceiling', 'x': 8750.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C027', 'stype': 'Ceiling', 'x': 11250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C028', 'stype': 'Ceiling', 'x': 13750.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C029', 'stype': 'Ceiling', 'x': 16250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C030', 'stype': 'Ceiling', 'x': 18750.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C031', 'stype': 'Ceiling', 'x': 21250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C032', 'stype': 'Ceiling', 'x': 23750.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C033', 'stype': 'Ceiling', 'x': 26250.0, 'y': 6250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C034', 'stype': 'Ceiling', 'x': 1250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C035', 'stype': 'Ceiling', 'x': 3750.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C036', 'stype': 'Ceiling', 'x': 6250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C037', 'stype': 'Ceiling', 'x': 8750.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C038', 'stype': 'Ceiling', 'x': 11250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C039', 'stype': 'Ceiling', 'x': 13750.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C040', 'stype': 'Ceiling', 'x': 16250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C041', 'stype': 'Ceiling', 'x': 18750.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C042', 'stype': 'Ceiling', 'x': 21250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C043', 'stype': 'Ceiling', 'x': 23750.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C044', 'stype': 'Ceiling', 'x': 26250.0, 'y': 8750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C045', 'stype': 'Ceiling', 'x': 1250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C046', 'stype': 'Ceiling', 'x': 3750.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C047', 'stype': 'Ceiling', 'x': 6250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C048', 'stype': 'Ceiling', 'x': 8750.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C049', 'stype': 'Ceiling', 'x': 11250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C050', 'stype': 'Ceiling', 'x': 13750.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C051', 'stype': 'Ceiling', 'x': 16250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C052', 'stype': 'Ceiling', 'x': 18750.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C053', 'stype': 'Ceiling', 'x': 21250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C054', 'stype': 'Ceiling', 'x': 23750.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C055', 'stype': 'Ceiling', 'x': 26250.0, 'y': 11250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C056', 'stype': 'Ceiling', 'x': 1250.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C057', 'stype': 'Ceiling', 'x': 3750.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C058', 'stype': 'Ceiling', 'x': 6250.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C059', 'stype': 'Ceiling', 'x': 8750.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C060', 'stype': 'Ceiling', 'x': 11250.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C061', 'stype': 'Ceiling', 'x': 13750.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C062', 'stype': 'Ceiling', 'x': 16250.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C063', 'stype': 'Ceiling', 'x': 18750.0, 'y': 14350.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C064', 'stype': 'Ceiling', 'x': 21250.0, 'y': 13750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C065', 'stype': 'Ceiling', 'x': 23750.0, 'y': 14350.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C066', 'stype': 'Ceiling', 'x': 26250.0, 'y': 14350.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C067', 'stype': 'Ceiling', 'x': 1250.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C068', 'stype': 'Ceiling', 'x': 3750.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C069', 'stype': 'Ceiling', 'x': 6250.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C070', 'stype': 'Ceiling', 'x': 8750.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C071', 'stype': 'Ceiling', 'x': 11250.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C072', 'stype': 'Ceiling', 'x': 13750.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C073', 'stype': 'Ceiling', 'x': 17350.0, 'y': 16250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C074', 'stype': 'Ceiling', 'x': 1250.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C075', 'stype': 'Ceiling', 'x': 3750.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C076', 'stype': 'Ceiling', 'x': 6250.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C077', 'stype': 'Ceiling', 'x': 8750.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C078', 'stype': 'Ceiling', 'x': 11250.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C079', 'stype': 'Ceiling', 'x': 13750.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C080', 'stype': 'Ceiling', 'x': 17350.0, 'y': 18750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C081', 'stype': 'Ceiling', 'x': 1250.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C082', 'stype': 'Ceiling', 'x': 3750.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C083', 'stype': 'Ceiling', 'x': 6250.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C084', 'stype': 'Ceiling', 'x': 8750.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C085', 'stype': 'Ceiling', 'x': 11250.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C086', 'stype': 'Ceiling', 'x': 13750.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C087', 'stype': 'Ceiling', 'x': 17350.0, 'y': 21250.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C088', 'stype': 'Ceiling', 'x': 1250.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C089', 'stype': 'Ceiling', 'x': 3750.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C090', 'stype': 'Ceiling', 'x': 6250.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C091', 'stype': 'Ceiling', 'x': 8750.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C092', 'stype': 'Ceiling', 'x': 11250.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C093', 'stype': 'Ceiling', 'x': 13750.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-C094', 'stype': 'Ceiling', 'x': 17350.0, 'y': 23750.0, 'z_def': 3024.6, 'z_top': 3050.0}, {'tag': 'SPK-A01', 'stype': 'InAisle', 'x': 2300.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A02', 'stype': 'InAisle', 'x': 4275.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A03', 'stype': 'InAisle', 'x': 6250.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A04', 'stype': 'InAisle', 'x': 7850.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A05', 'stype': 'InAisle', 'x': 10850.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A06', 'stype': 'InAisle', 'x': 13275.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A07', 'stype': 'InAisle', 'x': 15050.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A08', 'stype': 'InAisle', 'x': 16833.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A09', 'stype': 'InAisle', 'x': 18617.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}, {'tag': 'SPK-A10', 'stype': 'InAisle', 'x': 20400.0, 'y': 7135.0, 'z_def': 1890.0, 'z_top': 2000.0}]

ROUTES = {'chw_pipe': [[150.0, 4367.4, -480.0, 150.0, 12450.0, -480.0], [232.6, 9850.0, -480.0, 20450.0, 9850.0, -480.0], [232.6, 4450.0, -480.0, 20532.5, 4450.0, -480.0], [1450.0, 2050.0, -480.0, 1450.0, 4367.4, -480.0], [9150.0, 2050.0, -480.0, 9150.0, 4367.4, -480.0], [17050.0, 2050.0, -480.0, 17050.0, 4367.4, -480.0], [20450.0, 1467.5, -480.0, 20450.0, 4367.4, -480.0], [20532.5, 1550.0, -480.0, 24550.0, 1550.0, -480.0]], 'cable_tray': [[350.0, 3708.5, -205.0, 350.0, 12250.0, -205.0], [691.5, 4050.0, -205.0, 19850.0, 4050.0, -205.0], [691.5, 9450.0, -205.0, 19850.0, 9450.0, -205.0]], 'busway': [[150.0, 12650.0, -215.0, 150.0, 12814.0, -215.0], [214.0, 12750.0, -215.0, 1914.0, 12750.0, -215.0], [1850.0, 10186.0, -215.0, 1850.0, 12686.0, -215.0], [1914.0, 10250.0, -215.0, 20550.0, 10250.0, -215.0], [20450.0, 4914.0, -215.0, 20450.0, 10186.0, -215.0], [1850.0, 4850.0, -215.0, 20550.0, 4850.0, -215.0]]}

BW_SUPPORTS = [{'tag': 'BW-1-SUP-001', 'cx': 364.0, 'cy': 12750.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-002', 'cx': 1064.0, 'cy': 12750.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-003', 'cx': 1764.0, 'cy': 12750.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-004', 'cx': 1850.0, 'cy': 10336.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-005', 'cx': 1850.0, 'cy': 11436.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-006', 'cx': 1850.0, 'cy': 12536.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-007', 'cx': 2064.0, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-008', 'cx': 3373.7, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-009', 'cx': 4683.4, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-010', 'cx': 5993.1, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-011', 'cx': 7302.9, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-012', 'cx': 8612.6, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-013', 'cx': 9922.3, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-014', 'cx': 11232.0, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-015', 'cx': 12541.7, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-016', 'cx': 13851.4, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-017', 'cx': 15161.1, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-018', 'cx': 16470.9, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-019', 'cx': 17780.6, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-020', 'cx': 19090.3, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-021', 'cx': 20400.0, 'cy': 10250.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-022', 'cx': 20450.0, 'cy': 5064.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-023', 'cx': 20450.0, 'cy': 6307.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-024', 'cx': 20450.0, 'cy': 7550.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-025', 'cx': 20450.0, 'cy': 8793.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-026', 'cx': 20450.0, 'cy': 9616.0, 'z0': -600.0, 'z1': -288.5, 'wx': 128.0, 'wy': 40.0}, {'tag': 'BW-1-SUP-027', 'cx': 2000.0, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-028', 'cx': 3314.3, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-029', 'cx': 4628.6, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-030', 'cx': 5942.9, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-031', 'cx': 7257.1, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-032', 'cx': 8571.4, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-033', 'cx': 9885.7, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-034', 'cx': 11200.0, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-035', 'cx': 12514.3, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-036', 'cx': 13828.6, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-037', 'cx': 15142.9, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-038', 'cx': 16457.1, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-039', 'cx': 17771.4, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-040', 'cx': 19085.7, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}, {'tag': 'BW-1-SUP-041', 'cx': 20400.0, 'cy': 4850.0, 'z0': -600.0, 'z1': -288.5, 'wx': 40.0, 'wy': 128.0}]

CT_DROPS = [{'tag': 'CT-1-DROP-AB-01', 'cx': 2400.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-02', 'cx': 5000.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-03', 'cx': 7600.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-04', 'cx': 10200.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-05', 'cx': 13400.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-06', 'cx': 15800.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-07', 'cx': 18200.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-AB-08', 'cx': 19400.0, 'cy': 3668.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-09', 'cx': 2400.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-10', 'cx': 5000.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-11', 'cx': 7600.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-12', 'cx': 10200.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-13', 'cx': 13400.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-14', 'cx': 15800.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-15', 'cx': 18200.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'CT-1-DROP-CD-16', 'cx': 19400.0, 'cy': 9068.5, 'z0': -230.0, 'z1': -180.0, 'wx': 80.0, 'wy': 80.0}]

BW_TAPS = [{'tag': 'BW-1-TAP-AB-01', 'cx': 2400.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-02', 'cx': 5000.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-03', 'cx': 7600.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-04', 'cx': 10200.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-05', 'cx': 13400.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-06', 'cx': 15800.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-07', 'cx': 18200.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-AB-08', 'cx': 19400.0, 'cy': 4954.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-09', 'cx': 2400.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-10', 'cx': 5000.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-11', 'cx': 7600.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-12', 'cx': 10200.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-13', 'cx': 13400.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-14', 'cx': 15800.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-15', 'cx': 18200.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}, {'tag': 'BW-1-TAP-CD-16', 'cx': 19400.0, 'cy': 10354.0, 'z0': -240.0, 'z1': -190.0, 'wx': 80.0, 'wy': 80.0}]

CHW_DROPS = [{'tag': 'CHW-1-TERM-CRAH-01', 'crah': 'CRAH-01', 'cx': 1337.0, 'cy': 2050.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1619.4}, {'tag': 'CHW-1-TERM-CRAH-02', 'crah': 'CRAH-02', 'cx': 9263.0, 'cy': 2050.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1662.1}, {'tag': 'CHW-1-TERM-CRAH-03', 'crah': 'CRAH-03', 'cx': 17163.0, 'cy': 2050.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1637.8}, {'tag': 'CHW-1-TERM-CRAH-04', 'crah': 'CRAH-04', 'cx': 24550.0, 'cy': 1437.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1665.1}, {'tag': 'CHW-1-TERM-CRAH-A01', 'crah': 'CRAH-A01', 'cx': 4500.0, 'cy': 4337.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1450.0}, {'tag': 'CHW-1-TERM-CRAH-A02', 'crah': 'CRAH-A02', 'cx': 10700.0, 'cy': 4337.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1450.0}, {'tag': 'CHW-1-TERM-CRAH-A03', 'crah': 'CRAH-A03', 'cx': 17163.0, 'cy': 3000.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 650.0}, {'tag': 'CHW-1-TERM-CRAH-B01', 'crah': 'CRAH-B01', 'cx': 4500.0, 'cy': 4563.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}, {'tag': 'CHW-1-TERM-CRAH-B02', 'crah': 'CRAH-B02', 'cx': 10900.0, 'cy': 4563.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}, {'tag': 'CHW-1-TERM-CRAH-B03', 'crah': 'CRAH-B03', 'cx': 17100.0, 'cy': 4563.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}, {'tag': 'CHW-1-TERM-CRAH-C01', 'crah': 'CRAH-C01', 'cx': 4500.0, 'cy': 9737.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1450.0}, {'tag': 'CHW-1-TERM-CRAH-C02', 'crah': 'CRAH-C02', 'cx': 9300.0, 'cy': 9737.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1450.0}, {'tag': 'CHW-1-TERM-CRAH-C03', 'crah': 'CRAH-C03', 'cx': 17900.0, 'cy': 9737.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1450.0}, {'tag': 'CHW-1-TERM-CRAH-D01', 'crah': 'CRAH-D01', 'cx': 5100.0, 'cy': 9963.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}, {'tag': 'CHW-1-TERM-CRAH-D02', 'crah': 'CRAH-D02', 'cx': 10900.0, 'cy': 9963.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}, {'tag': 'CHW-1-TERM-CRAH-D03', 'crah': 'CRAH-D03', 'cx': 18300.0, 'cy': 9963.0, 'z0': -510.0, 'z1': -450.0, 'wx': 60.0, 'wy': 60.0, 'dist_to_crah_mm': 1485.0}]

DIAGNOSTICS = {'total_route_length_mm': 156300.0, 'min_tray_busway_separation_mm': 394.5, 'max_unsupported_busway_span_mm': 1314.3, 'lengths': {'cable_tray': {'total_mm': 46858.5, 'under_floor_mm': 46858.5, 'overhead_mm': 0.0, 'clear_height_band_0_to_2600_mm': 0.0, 'above_2600_mm': 0.0, 'tier_z_mm': -205.0, 'segment_count': 3}, 'busway': {'total_mm': 46972.0, 'under_floor_mm': 46972.0, 'overhead_mm': 0.0, 'clear_height_band_0_to_2600_mm': 0.0, 'above_2600_mm': 0.0, 'tier_z_mm': -215.0, 'segment_count': 6}, 'chw_pipe': {'total_mm': 62469.5, 'under_floor_mm': 62469.5, 'overhead_mm': 0.0, 'clear_height_band_0_to_2600_mm': 0.0, 'above_2600_mm': 0.0, 'tier_z_mm': -480.0, 'segment_count': 8}}, 'pdu_metrics': [{'tag': 'PDU-01', 'plan_clearance_to_chw_mm': 765.8, 'vertical_offset_chw_below_pdu_top_mm': 2354.8, 'chw_in_1800mm_above_pdu': False}, {'tag': 'PDU-02', 'plan_clearance_to_chw_mm': 2530.3, 'vertical_offset_chw_below_pdu_top_mm': 2354.8, 'chw_in_1800mm_above_pdu': False}, {'tag': 'PDU-03', 'plan_clearance_to_chw_mm': 2265.3, 'vertical_offset_chw_below_pdu_top_mm': 2354.8, 'chw_in_1800mm_above_pdu': False}, {'tag': 'PDU-04', 'plan_clearance_to_chw_mm': 3723.3, 'vertical_offset_chw_below_pdu_top_mm': 2354.8, 'chw_in_1800mm_above_pdu': False}], 'crah_details': [{'tag': 'CRAH-01', 'type': 'Perimeter', 'dist_2d_mm': 1619.4, 'dist_3d_center_mm': 2193.8}, {'tag': 'CRAH-02', 'type': 'Perimeter', 'dist_2d_mm': 1662.1, 'dist_3d_center_mm': 2225.5}, {'tag': 'CRAH-03', 'type': 'Perimeter', 'dist_2d_mm': 1637.8, 'dist_3d_center_mm': 2207.5}, {'tag': 'CRAH-04', 'type': 'Perimeter', 'dist_2d_mm': 1665.1, 'dist_3d_center_mm': 2227.8}, {'tag': 'CRAH-A01', 'type': 'InRow', 'dist_2d_mm': 1450.0, 'dist_3d_center_mm': 2071.9}, {'tag': 'CRAH-A02', 'type': 'InRow', 'dist_2d_mm': 1450.0, 'dist_3d_center_mm': 2071.9}, {'tag': 'CRAH-A03', 'type': 'InRow', 'dist_2d_mm': 650.0, 'dist_3d_center_mm': 1616.4}, {'tag': 'CRAH-B01', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}, {'tag': 'CRAH-B02', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}, {'tag': 'CRAH-B03', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}, {'tag': 'CRAH-C01', 'type': 'InRow', 'dist_2d_mm': 1450.0, 'dist_3d_center_mm': 2071.9}, {'tag': 'CRAH-C02', 'type': 'InRow', 'dist_2d_mm': 1450.0, 'dist_3d_center_mm': 2071.9}, {'tag': 'CRAH-C03', 'type': 'InRow', 'dist_2d_mm': 1450.0, 'dist_3d_center_mm': 2071.9}, {'tag': 'CRAH-D01', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}, {'tag': 'CRAH-D02', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}, {'tag': 'CRAH-D03', 'type': 'InRow', 'dist_2d_mm': 1485.0, 'dist_3d_center_mm': 2096.6}]}


# ============================================================================
# GEOMETRY & PLACEMENT HELPERS (IFC4, mm project units, metre API transforms)
# ============================================================================

def make_matrix(cx_mm, cy_mm, cz_mm, rot_deg=0.0):
    """4x4 placement matrix with translations in METRES for ifcopenshell.api."""
    rad = math.radians(rot_deg)
    c, s = math.cos(rad), math.sin(rad)
    m = np.eye(4, dtype=float)
    m[0, 0], m[0, 1] = c, -s
    m[1, 0], m[1, 1] = s, c
    m[0, 3] = cx_mm / 1000.0
    m[1, 3] = cy_mm / 1000.0
    m[2, 3] = cz_mm / 1000.0
    return m


def make_pipe_matrix(x0_mm, y0_mm, z0_mm, axis):
    """4x4 placement matrix orienting local +Z along world +X or +Y (right-handed)."""
    m = np.eye(4, dtype=float)
    if axis == "X":
        # local X -> +Y, local Y -> +Z, local Z -> +X (det = +1)
        m[0, 0], m[0, 1], m[0, 2] = 0.0, 0.0, 1.0
        m[1, 0], m[1, 1], m[1, 2] = 1.0, 0.0, 0.0
        m[2, 0], m[2, 1], m[2, 2] = 0.0, 1.0, 0.0
    else:
        # local X -> -X, local Y -> +Z, local Z -> +Y (det = +1)
        m[0, 0], m[0, 1], m[0, 2] = -1.0, 0.0, 0.0
        m[1, 0], m[1, 1], m[1, 2] = 0.0, 0.0, 1.0
        m[2, 0], m[2, 1], m[2, 2] = 0.0, 1.0, 0.0
    m[0, 3] = x0_mm / 1000.0
    m[1, 3] = y0_mm / 1000.0
    m[2, 3] = z0_mm / 1000.0
    return m


def rect_shape(f, ctx, w_mm, d_mm, h_mm):
    pos2d = f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0)))
    prof = f.createIfcRectangleProfileDef("AREA", None, pos2d, float(w_mm), float(d_mm))
    pos3d = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0)))
    solid = f.createIfcExtrudedAreaSolid(prof, pos3d, f.createIfcDirection((0.0, 0.0, 1.0)), float(h_mm))
    rep = f.createIfcShapeRepresentation(ctx, "Body", "SweptSolid", [solid])
    return f.createIfcProductDefinitionShape(None, None, [rep])


def cyl_shape(f, ctx, radius_mm, length_mm):
    pos2d = f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0)))
    prof = f.createIfcCircleProfileDef("AREA", None, pos2d, float(radius_mm))
    pos3d = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0)))
    solid = f.createIfcExtrudedAreaSolid(prof, pos3d, f.createIfcDirection((0.0, 0.0, 1.0)), float(length_mm))
    rep = f.createIfcShapeRepresentation(ctx, "Body", "SweptSolid", [solid])
    return f.createIfcProductDefinitionShape(None, None, [rep])


def poly_shape(f, ctx, pts_2d_mm, h_mm):
    pts = [f.createIfcCartesianPoint((float(x), float(y))) for x, y in pts_2d_mm]
    pts.append(pts[0])
    prof = f.createIfcArbitraryClosedProfileDef("AREA", None, f.createIfcPolyline(pts))
    pos3d = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0)))
    solid = f.createIfcExtrudedAreaSolid(prof, pos3d, f.createIfcDirection((0.0, 0.0, 1.0)), float(h_mm))
    rep = f.createIfcShapeRepresentation(ctx, "Body", "SweptSolid", [solid])
    return f.createIfcProductDefinitionShape(None, None, [rep])


def attach_pset(f, element, name, props):
    pset = ifcopenshell.api.run("pset.add_pset", f, product=element, name=name)
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)


def seg_axis(s):
    return "X" if abs(s[3] - s[0]) >= abs(s[4] - s[1]) else "Y"


def build_model(out_path):
    f = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject", name="Meridian Data Center Phase 1")
    ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "MILLIMETRE"})

    model_ctx = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body_ctx = ifcopenshell.api.run(
        "context.add_context", f,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=model_ctx,
    )

    site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite", name="Meridian Site")
    building = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding", name="Data Center Building 1")
    storey = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Data Hall 1 Level")
    storey.Elevation = 0.0
    space = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSpace", name="Data Hall 1")

    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=project, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[building])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=building, products=[storey])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=storey, products=[space])

    attach_pset(f, space, "Pset_DCM_Hall", {
        "ProjectNumber": "MDC-2026-014",
        "HallName": "Data Hall 1",
        "FloorArea_m2": 577.44,
        "ClearHeight_mm": 2600.0,
        "SoffitElevation_mm": 3050.0,
        "SlabElevation_mm": -600.0,
        "AccessFloorThickness_mm": 35.0,
        "UnderFloorPlenum_mm": 565.0,
        "UsableUnderFloorZone_mm": 545.0,
        "TilePitch_mm": 600.0,
        "StructuralGridPitch_mm": 7200.0,
        "GridOffset_mm": 150.0,
        "TotalRouteLength_mm": float(DIAGNOSTICS["total_route_length_mm"]),
        "MinTrayBuswaySeparation_mm": float(DIAGNOSTICS["min_tray_busway_separation_mm"]),
        "MaxUnsupportedBuswaySpan_mm": float(DIAGNOSTICS["max_unsupported_busway_span_mm"]),
    })

    products = []

    # 1. Access Floor Slab (35 mm panel, Z = -35..0 mm)
    slab = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSlab", name="AccessFloor", predefined_type="FLOOR")
    slab.ObjectType = "AccessFloor"
    slab.Tag = "AF-01"
    slab.Representation = poly_shape(f, body_ctx, ROOM_POLY, 35.0)
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=slab, matrix=make_matrix(0.0, 0.0, -35.0))
    attach_pset(f, slab, "Pset_DCM_AccessFloor", {
        "Thickness_mm": 35.0,
        "TopElevation_mm": 0.0,
        "UndersideElevation_mm": -35.0,
        "PlenumDepth_mm": 565.0,
        "TilePitch_mm": 600.0,
    })
    products.append(slab)

    # 2. Structural Columns (8)
    for col in COLUMNS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcColumn", name=col["tag"], predefined_type="COLUMN")
        el.ObjectType = "Column"
        el.Tag = col["tag"]
        el.Representation = rect_shape(f, body_ctx, col["w"], col["d"], col["h"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(col["cx"], col["cy"], 0.0))
        attach_pset(f, el, "Pset_DCM_Column", {
            "Tag": col["tag"],
            "GridX": col["gx"],
            "GridY": col["gy"],
            "Width_mm": float(col["w"]),
            "Depth_mm": float(col["d"]),
            "Height_mm": float(col["h"]),
        })
        products.append(el)

    # 3. Server & Distributor Racks (94)
    for r in RACKS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFurniture", name=r["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "Rack"
        el.Tag = r["tag"]
        el.Representation = rect_shape(f, body_ctx, r["w"], r["d"], r["h"])
        rot = 0.0 if r["facing"] == "NORTH" else 180.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(r["cx"], r["cy"], 0.0, rot))
        attach_pset(f, el, "Pset_DCM_Rack", {
            "Tag": r["tag"],
            "Row": r["row"],
            "CabinetType": r["ctype"],
            "Role": r["role"],
            "Width_mm": float(r["w"]),
            "Depth_mm": float(r["d"]),
            "Height_mm": float(r["h"]),
            "RackUnits": 42,
            "RatedPower_kW": 8.0,
            "MaxLoad_kg": 1363.0,
            "Facing": r["facing"],
            "TileAddress": r["tile"],
        })
        products.append(el)

    # 4. CRAH Units (16: 4 perimeter + 12 in-row)
    crah_dist_map = {item["tag"]: item for item in DIAGNOSTICS["crah_details"]}
    for c in CRAHS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcUnitaryEquipment", name=c["tag"], predefined_type="AIRHANDLER")
        el.ObjectType = "CRAH"
        el.Tag = c["tag"]
        el.Representation = rect_shape(f, body_ctx, c["w"], c["d"], c["h"])
        rot = 0.0 if c["facing"] == "NORTH" else 180.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(c["cx"], c["cy"], 0.0, rot))
        cm = crah_dist_map[c["tag"]]
        attach_pset(f, el, "Pset_DCM_CRAH", {
            "Tag": c["tag"],
            "CRAHType": c["crah_type"],
            "Row": c["row"],
            "Width_mm": float(c["w"]),
            "Depth_mm": float(c["d"]),
            "Height_mm": float(c["h"]),
            "CoolingCapacity_kW": float(c["capacity_kw"]),
            "Airflow_m3h": float(c["airflow_m3h"]),
            "PipeConnection": c["pipe_dn"],
            "Facing": c["facing"],
            "TileAddress": c["tile"],
            "NearestCHWPlanDistance_mm": float(cm["dist_2d_mm"]),
            "NearestCHW3DDistance_mm": float(cm["dist_3d_center_mm"]),
        })
        products.append(el)

    # 5. PDUs (4)
    pdu_map = {item["tag"]: item for item in DIAGNOSTICS["pdu_metrics"]}
    for p in PDUS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcElectricDistributionBoard", name=p["tag"], predefined_type="DISTRIBUTIONBOARD")
        el.ObjectType = "PDU"
        el.Tag = p["tag"]
        el.Representation = rect_shape(f, body_ctx, p["w"], p["d"], p["h"])
        rot = 0.0 if p["facing"] == "NORTH" else 180.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(p["cx"], p["cy"], 0.0, rot))
        pm = pdu_map[p["tag"]]
        attach_pset(f, el, "Pset_DCM_PDU", {
            "Tag": p["tag"],
            "RowServed": p["row"],
            "TileAddress": p["tile"],
            "Width_mm": float(p["w"]),
            "Depth_mm": float(p["d"]),
            "Height_mm": float(p["h"]),
            "Rating_kVA": float(p["rating_kva"]),
            "Facing": p["facing"],
            "WorkingSpaceFront_mm": 900.0,
            "DedicatedSpaceAbove_mm": 1800.0,
            "AchievedCHWPlanClearance_mm": float(pm["plan_clearance_to_chw_mm"]),
            "AchievedCHWVerticalOffsetBelowTop_mm": float(pm["vertical_offset_chw_below_pdu_top_mm"]),
            "CHWInDedicatedSpaceAbove": False,
        })
        products.append(el)

    # 6. Cold-Aisle Containment CAC-BC (4 roof panels + 4 end doors)
    for rp in CAC_ROOFS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcPlate", name=rp["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "ContainmentRoof"
        el.Tag = rp["tag"]
        el.Representation = rect_shape(f, body_ctx, rp["x1"] - rp["x0"], rp["y1"] - rp["y0"], rp["z1"] - rp["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix((rp["x0"] + rp["x1"]) / 2.0, (rp["y0"] + rp["y1"]) / 2.0, rp["z0"]))
        attach_pset(f, el, "Pset_DCM_Containment", {
            "Tag": rp["tag"],
            "ContainmentSystem": "CAC-BC",
            "Aisle": "B/C",
            "ComponentType": "RoofPanel",
            "RoofWidth_mm": 1530.0,
            "RoofThickness_mm": 55.5,
            "RoofUnderside_mm": 2000.0,
        })
        products.append(el)

    for dr in CAC_DOORS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcDoor", name=dr["tag"], predefined_type="DOOR")
        el.ObjectType = "ContainmentDoor"
        el.Tag = dr["tag"]
        el.Representation = rect_shape(f, body_ctx, dr["x1"] - dr["x0"], dr["y1"] - dr["y0"], dr["z1"] - dr["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix((dr["x0"] + dr["x1"]) / 2.0, (dr["y0"] + dr["y1"]) / 2.0, dr["z0"]))
        attach_pset(f, el, "Pset_DCM_Containment", {
            "Tag": dr["tag"],
            "ContainmentSystem": "CAC-BC",
            "Aisle": "B/C",
            "ComponentType": "EndDoor",
            "DoorThickness_mm": 60.0,
            "DoorHeight_mm": 2055.5,
        })
        products.append(el)

    # 7. Sprinkler Heads (104: 94 ceiling + 10 in-aisle)
    for sp in SPRINKLERS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcFireSuppressionTerminal", name=sp["tag"], predefined_type="SPRINKLER")
        el.ObjectType = "Sprinkler"
        el.Tag = sp["tag"]
        h = sp["z_top"] - sp["z_def"]
        el.Representation = cyl_shape(f, body_ctx, 25.0, h)
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(sp["x"], sp["y"], sp["z_def"]))
        attach_pset(f, el, "Pset_DCM_Sprinkler", {
            "Tag": sp["tag"],
            "SprinklerType": sp["stype"],
            "DeflectorElevation_mm": float(sp["z_def"]),
            "StandoffRequired_mm": 460.0,
            "AchievedClearanceToCableTray_mm": round(float(sp["z_def"]) - (-141.5), 1),
            "AchievedClearanceToBusway_mm": round(float(sp["z_def"]) - (-141.5), 1),
            "AchievedClearanceToCHW_mm": round(float(sp["z_def"]) - (-395.85), 1),
        })
        products.append(el)

    # 8. Routed Services (Under-floor Plenum, 2 clear vertical tiers)
    # 8a. Telecom Cable Tray CT-1 (683 x 127 mm, Z = -205 mm)
    ct_len_info = DIAGNOSTICS["lengths"]["cable_tray"]
    for idx, s in enumerate(ROUTES["cable_tray"], 1):
        ax = seg_axis(s)
        L = math.hypot(s[3] - s[0], s[4] - s[1])
        w, h = 683.0, 127.0
        dx_box, dy_box = (L, w) if ax == "X" else (w, L)
        cx, cy, cz = (s[0] + s[3]) / 2.0, (s[1] + s[4]) / 2.0, s[2] - h / 2.0
        tag = f"CT-1-SEG-{idx:02d}"
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCableCarrierSegment", name=tag, predefined_type="CABLELADDERSEGMENT")
        el.ObjectType = "CableTray"
        el.Tag = tag
        el.Representation = rect_shape(f, body_ctx, dx_box, dy_box, h)
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(cx, cy, cz))
        attach_pset(f, el, "Pset_DCM_Pathway", {
            "ServiceTag": "CT-1",
            "ServiceType": "TelecomCableTray",
            "Zone": "UnderFloorPlenum",
            "TierElevation_mm": float(s[2]),
            "Width_mm": w,
            "Height_mm": h,
            "SegmentLength_mm": round(L, 1),
            "ServiceTotalLength_mm": float(ct_len_info["total_mm"]),
            "UnderFloorLength_mm": float(ct_len_info["under_floor_mm"]),
            "OverheadLength_mm": float(ct_len_info["overhead_mm"]),
            "MinTrayBuswaySeparation_mm": float(DIAGNOSTICS["min_tray_busway_separation_mm"]),
        })
        products.append(el)

    # 8b. Power Busway BW-1 (128 x 147 mm, Z = -215 mm)
    bw_len_info = DIAGNOSTICS["lengths"]["busway"]
    for idx, s in enumerate(ROUTES["busway"], 1):
        ax = seg_axis(s)
        L = math.hypot(s[3] - s[0], s[4] - s[1])
        w, h = 128.0, 147.0
        dx_box, dy_box = (L, w) if ax == "X" else (w, L)
        cx, cy, cz = (s[0] + s[3]) / 2.0, (s[1] + s[4]) / 2.0, s[2] - h / 2.0
        tag = f"BW-1-SEG-{idx:02d}"
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCableSegment", name=tag, predefined_type="BUSBARSEGMENT")
        el.ObjectType = "Busway"
        el.Tag = tag
        el.Representation = rect_shape(f, body_ctx, dx_box, dy_box, h)
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(cx, cy, cz))
        attach_pset(f, el, "Pset_DCM_Pathway", {
            "ServiceTag": "BW-1",
            "ServiceType": "PowerBusway",
            "Zone": "UnderFloorPlenum",
            "TierElevation_mm": float(s[2]),
            "Width_mm": w,
            "Height_mm": h,
            "SegmentLength_mm": round(L, 1),
            "ServiceTotalLength_mm": float(bw_len_info["total_mm"]),
            "UnderFloorLength_mm": float(bw_len_info["under_floor_mm"]),
            "OverheadLength_mm": float(bw_len_info["overhead_mm"]),
            "MinTrayBuswaySeparation_mm": float(DIAGNOSTICS["min_tray_busway_separation_mm"]),
            "MaxSupportSpacingLimit_mm": 1500.0,
            "MaxUnsupportedSpanAchieved_mm": float(DIAGNOSTICS["max_unsupported_busway_span_mm"]),
        })
        products.append(el)

    # 8c. Chilled Water Pipe CHW-1 (DN100, bare OD 114.3 mm, 25.4 mm insulation -> 168.3 mm jacket, Z = -480 mm)
    chw_len_info = DIAGNOSTICS["lengths"]["chw_pipe"]
    for idx, s in enumerate(ROUTES["chw_pipe"], 1):
        ax = seg_axis(s)
        L = math.hypot(s[3] - s[0], s[4] - s[1])
        r_bare = 114.3 / 2.0
        x0 = min(s[0], s[3]) if ax == "X" else s[0]
        y0 = s[1] if ax == "X" else min(s[1], s[4])
        z0 = s[2]
        tag = f"CHW-1-SEG-{idx:02d}"
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcPipeSegment", name=tag, predefined_type="RIGIDSEGMENT")
        el.ObjectType = "CHWPipe"
        el.Tag = tag
        el.Representation = cyl_shape(f, body_ctx, r_bare, L)
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_pipe_matrix(x0, y0, z0, ax))
        attach_pset(f, el, "Pset_DCM_Pathway", {
            "ServiceTag": "CHW-1",
            "ServiceType": "ChilledWaterPipe",
            "Zone": "UnderFloorPlenum",
            "TierElevation_mm": float(s[2]),
            "NominalDiameter_mm": 100.0,
            "OuterDiameter_mm": 114.3,
            "InsulationThickness_mm": 25.4,
            "InsulatedOD_mm": 168.3,
            "SegmentLength_mm": round(L, 1),
            "ServiceTotalLength_mm": float(chw_len_info["total_mm"]),
            "UnderFloorLength_mm": float(chw_len_info["under_floor_mm"]),
            "OverheadLength_mm": float(chw_len_info["overhead_mm"]),
        })
        products.append(el)

    # 9. Busway Supports (Diagnostic #4: <= 1500 mm spacing per E-101 Note 4)
    for sup in BW_SUPPORTS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=sup["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "BuswaySupport"
        el.Tag = sup["tag"]
        el.Representation = rect_shape(f, body_ctx, sup["wx"], sup["wy"], sup["z1"] - sup["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(sup["cx"], sup["cy"], sup["z0"]))
        attach_pset(f, el, "Pset_DCM_Support", {
            "Tag": sup["tag"],
            "ServiceSupported": "BW-1",
            "MaxSpacingCode_mm": 1500.0,
            "MaxUnsupportedSpanAchieved_mm": float(DIAGNOSTICS["max_unsupported_busway_span_mm"]),
        })
        products.append(el)

    # 10. Service Drops / Taps / Terminations (Diagnostic #5)
    for dr in CT_DROPS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=dr["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "CableTrayDrop"
        el.Tag = dr["tag"]
        el.Representation = rect_shape(f, body_ctx, dr["wx"], dr["wy"], dr["z1"] - dr["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(dr["cx"], dr["cy"], dr["z0"]))
        attach_pset(f, el, "Pset_DCM_Drop", {"Tag": dr["tag"], "Service": "CT-1", "DropType": "CableTrayDrop"})
        products.append(el)

    for tp in BW_TAPS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=tp["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "BuswayTap"
        el.Tag = tp["tag"]
        el.Representation = rect_shape(f, body_ctx, tp["wx"], tp["wy"], tp["z1"] - tp["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(tp["cx"], tp["cy"], tp["z0"]))
        attach_pset(f, el, "Pset_DCM_Drop", {"Tag": tp["tag"], "Service": "BW-1", "DropType": "BuswayTap"})
        products.append(el)

    for cd in CHW_DROPS:
        el = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=cd["tag"], predefined_type="USERDEFINED")
        el.ObjectType = "CHWDrop"
        el.Tag = cd["tag"]
        el.Representation = rect_shape(f, body_ctx, cd["wx"], cd["wy"], cd["z1"] - cd["z0"])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el, matrix=make_matrix(cd["cx"], cd["cy"], cd["z0"]))
        attach_pset(f, el, "Pset_DCM_Drop", {
            "Tag": cd["tag"],
            "Service": "CHW-1",
            "DropType": "CHWTermination",
            "TargetCRAH": cd["crah"],
            "DistanceToCRAH_mm": float(cd["dist_to_crah_mm"]),
        })
        products.append(el)

    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey, products=products)

    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir and not os.path.exists(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    f.write(out_path)


if __name__ == "__main__":
    build_model(OUT_PATH)
