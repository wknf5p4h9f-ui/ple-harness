"""Self-contained IFC4 generator for Meridian Data Center Phase 1, Data Hall 1
(dc_model hall_seed000_d000).

Rebuilds the full coordination background (access floor, 6 structural columns,
128 server/distributor cabinets, 4 perimeter CRAHs, 18 in-row CRAHs, 6 PDUs,
2 cold-aisle containment systems with 4 roof panels and 8 end doors, 63 ceiling
sprinklers and 16 in-aisle sprinklers) and routes the three MEP services
(Power Busway BW-1 overhead, Telecom Cable Tray CT-1 under-floor, Chilled-Water
Pipe CHW-1 under-floor) clash-free and code-compliant.

Usage: python3 output/solution.py [OUT_PATH]
"""
import hashlib
import math
import os
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid

DEFAULT_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.ifc")
OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT

# --- Room & Vertical Datums (A-101, A-301, A-602; units = mm) ---
ROOM_W = 27000.0
ROOM_D = 21000.0
CLEAR_H = 3600.0
PLENUM_DEPTH = 900.0
ACCESS_FLOOR_THK = 35.0

# --- Structural Columns (A-101, A-301 Note 4, F-101 Detail 2) ---
COLUMNS = [
    ("COL-A1", "A-1", 8400.0, 8400.0),
    ("COL-B1", "B-1", 16800.0, 8400.0),
    ("COL-C1", "C-1", 25200.0, 8400.0),
    ("COL-A2", "A-2", 8400.0, 16800.0),
    ("COL-B2", "B-2", 16800.0, 16800.0),
    ("COL-C2", "C-2", 25200.0, 16800.0),
]

# --- Cabinet Rows & In-Row CRAHs (A-101, A-601, M-101) ---
ROW_START_X = 1800.0
CA_EAST_X = 11400.0
BAY_WIDTHS = {"C1": 600.0, "N1": 800.0, "CU": 600.0, "SP": 600.0, "-600": 600.0}

ROW_SPECS = [
    ("A", 3000.0, "SOUTH",
     [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 1), ("C1", 3), ("CU", 1)],
     [("C1", 6), ("SP", 1), ("CU", 1), ("C1", 5)]),
    ("B", 6000.0, "NORTH",
     [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 2), ("CU", 1)],
     [("C1", 7), ("SP", 1), ("CU", 1), ("C1", 5)]),
    ("C", 8400.0, "SOUTH",
     [("C1", 3), ("CU", 1), ("C1", 6), ("-600", 2), ("CU", 1)],
     [("N1", 1), ("C1", 4), ("CU", 1), ("SP", 1), ("C1", 1), ("-600", 2), ("C1", 3)]),
    ("D", 11400.0, "NORTH",
     [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 2), ("C1", 2), ("CU", 1)],
     [("C1", 7), ("SP", 1), ("CU", 1), ("C1", 5)]),
    ("E", 13800.0, "SOUTH",
     [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 1), ("C1", 1), ("CU", 1)],
     [("C1", 6), ("SP", 1), ("CU", 1), ("C1", 5)]),
    ("F", 16800.0, "NORTH",
     [("C1", 4), ("CU", 1), ("C1", 5), ("-600", 2), ("CU", 1)],
     [("N1", 2), ("C1", 5), ("SP", 1), ("-600", 1), ("CU", 1), ("C1", 4)]),
]

# --- Perimeter CRAHs (A-101, A-601, M-101) ---
PERIMETER_CRAHS = [
    ("CRAH-01", 600.0, 0.0, "B01"),
    ("CRAH-02", 9000.0, 0.0, "P01"),
    ("CRAH-03", 16800.0, 0.0, "AC01"),
    ("CRAH-04", 25200.0, 0.0, "AQ01"),
]

# --- Power Distribution Units (A-101, A-601, E-101) ---
PDUS = [
    ("PDU-01", "A", 21000.0, 2400.0, "SOUTH", "AJ05"),
    ("PDU-02", "B", 21600.0, 5787.0, "NORTH", "AK10"),
    ("PDU-03", "C", 21200.0, 7800.0, "SOUTH", "AJ14"),
    ("PDU-04", "D", 21600.0, 11187.0, "NORTH", "AK19"),
    ("PDU-05", "E", 21000.0, 13200.0, "SOUTH", "AJ23"),
    ("PDU-06", "F", 22000.0, 16587.0, "NORTH", "AK28"),
]

# --- Cold-Aisle Containment (A-101, A-301 Detail 3, A-602) ---
CONTAINMENT_AISLES = [
    ("CAC-BC", 7200.0, [(1800.0, 10000.0), (11400.0, 19800.0)]),
    ("CAC-DE", 12600.0, [(1800.0, 10000.0), (11400.0, 19800.0)]),
]

# --- Sprinkler Grid: 63 Ceiling + 16 In-Aisle (F-101, A-301) ---
SPRINKLER_CEIL_XS = [1500.0 + 3000.0 * i for i in range(9)]
SPRINKLER_CEIL_YS = [1500.0 + 3000.0 * j for j in range(7)]
SPRINKLER_RELOC = {
    (16500.0, 16500.0): (16400.0, 16500.0),
    (25500.0, 16500.0): (25500.0, 16400.0),
}
IN_AISLE_XS = [2300.0, 4767.0, 7233.0, 9700.0, 11900.0, 14367.0, 16833.0, 19300.0]

# --- Coordinated MEP Route Segments (straight, axis-aligned, mm centrelines) ---
# Power Busway BW-1: 128 W x 147 H mm, Overhead Z = +2850 mm (2776.5..2923.5 mm)
BUSWAY_SEGMENTS = [
    [
        50.0,
        9950.0,
        2850.0,
        17850.0,
        9950.0,
        2850.0
    ],
    [
        1950.0,
        4614.0,
        2850.0,
        1950.0,
        9886.0,
        2850.0
    ],
    [
        1850.0,
        4550.0,
        2850.0,
        17850.0,
        4550.0,
        2850.0
    ],
    [
        2550.0,
        10014.0,
        2850.0,
        2550.0,
        15286.0,
        2850.0
    ],
    [
        2450.0,
        15350.0,
        2850.0,
        18450.0,
        15350.0,
        2850.0
    ]
]

# Telecom Cable Tray CT-1: 683 W x 127 H mm, Under-Floor Z = -220 mm (-283.5..-156.5 mm)
CABLE_TRAY_SEGMENTS = [
    [
        50.0,
        9950.0,
        -220.0,
        17850.0,
        9950.0,
        -220.0
    ],
    [
        1950.0,
        4891.5,
        -220.0,
        1950.0,
        9608.5,
        -220.0
    ],
    [
        1650.0,
        4550.0,
        -220.0,
        17850.0,
        4550.0,
        -220.0
    ],
    [
        2550.0,
        10291.5,
        -220.0,
        2550.0,
        15691.5,
        -220.0
    ],
    [
        2891.5,
        15350.0,
        -220.0,
        18450.0,
        15350.0,
        -220.0
    ]
]

# Chilled-Water Pipe CHW-1: DN100 steel (bare OD 114.3 mm, 25.4 mm ins -> 165.1 mm / ASTM C585 168.3 mm)
# Under-Floor Z = -580 mm (bare -637.15..-522.85 mm, insulated -662.55..-497.45 mm)
CHW_PIPE_SEGMENTS = [
    [
        50.0,
        9950.0,
        -580.0,
        17850.0,
        9950.0,
        -580.0
    ],
    [
        1950.0,
        4632.6,
        -580.0,
        1950.0,
        9867.5,
        -580.0
    ],
    [
        1850.0,
        4550.0,
        -580.0,
        17850.0,
        4550.0,
        -580.0
    ],
    [
        2050.0,
        2132.6,
        -580.0,
        2050.0,
        4467.4,
        -580.0
    ],
    [
        1850.0,
        2050.0,
        -580.0,
        25050.0,
        2050.0,
        -580.0
    ],
    [
        2550.0,
        10032.5,
        -580.0,
        2550.0,
        15267.5,
        -580.0
    ],
    [
        2450.0,
        15350.0,
        -580.0,
        18450.0,
        15350.0,
        -580.0
    ]
]


def det_guid(key: str) -> str:
    return ifcopenshell.guid.compress(hashlib.md5(key.encode("utf-8")).hexdigest())


def idx_to_col(idx: int) -> str:
    n = idx + 1
    out = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        out = chr(ord("A") + r) + out
    return out


def tile_addr(x_sw: float, y_sw: float) -> str:
    col = int(x_sw // 600)
    row = int(y_sw // 600) + 1
    return f"{idx_to_col(col)}{row:02d}"


def facing_yaw(facing: str) -> float:
    return 0.0 if facing == "SOUTH" else 180.0


def make_matrix(cx_mm: float, cy_mm: float, z0_mm: float, yaw_deg: float = 0.0) -> np.ndarray:
    """4x4 placement matrix with translation in SI metres (ifcopenshell converts to mm)."""
    rad = math.radians(yaw_deg)
    c, s = math.cos(rad), math.sin(rad)
    M = np.eye(4, dtype=float)
    M[0, 0], M[0, 1] = c, -s
    M[1, 0], M[1, 1] = s, c
    M[0, 3] = cx_mm / 1000.0
    M[1, 3] = cy_mm / 1000.0
    M[2, 3] = z0_mm / 1000.0
    return M


def add_box_geom(f, body_ctx, product, w_mm: float, d_mm: float, h_mm: float):
    """Centred rectangle (w_mm x d_mm) in XY extruded +h_mm in Z (2D profile points only)."""
    pos2d = f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0)))
    prof = f.createIfcRectangleProfileDef("AREA", None, pos2d, float(w_mm), float(d_mm))
    pos3d = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0)))
    zdir = f.createIfcDirection((0.0, 0.0, 1.0))
    solid = f.createIfcExtrudedAreaSolid(prof, pos3d, zdir, float(h_mm))
    rep = f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [solid])
    product.Representation = f.createIfcProductDefinitionShape(None, None, [rep])


def add_cyl_z_geom(f, body_ctx, product, radius_mm: float, length_mm: float):
    """Circle of radius_mm in local XY extruded +length_mm along local +Z."""
    pos2d = f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0)))
    prof = f.createIfcCircleProfileDef("AREA", None, pos2d, float(radius_mm))
    pos3d = f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0)))
    zdir = f.createIfcDirection((0.0, 0.0, 1.0))
    solid = f.createIfcExtrudedAreaSolid(prof, pos3d, zdir, float(length_mm))
    rep = f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [solid])
    product.Representation = f.createIfcProductDefinitionShape(None, None, [rep])


def add_pset(f, product, pset_name: str, props: dict):
    pset = ifcopenshell.api.run("pset.add_pset", f, product=product, name=pset_name)
    pset.GlobalId = det_guid(f"pset:{product.GlobalId}:{pset_name}")
    ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties=props)


def make_pipe_matrix(x0: float, y0: float, z0: float, x1: float, y1: float, z1: float):
    """Return (4x4 placement matrix in metres, segment length in mm) aligning local +Z along axis."""
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    M = np.eye(4, dtype=float)
    if abs(dx) >= abs(dy) and abs(dx) >= abs(dz):
        length = abs(dx)
        xs = min(x0, x1)
        # Local +Z -> World +X; Local +X -> World +Y; Local +Y -> World +Z (det = +1)
        M[:3, :3] = np.array([
            [0.0, 0.0, 1.0],
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
        ])
        M[:3, 3] = [xs / 1000.0, y0 / 1000.0, z0 / 1000.0]
    elif abs(dy) >= abs(dz):
        length = abs(dy)
        ys = min(y0, y1)
        # Local +Z -> World +Y; Local +X -> World +Z; Local +Y -> World +X (det = +1)
        M[:3, :3] = np.array([
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0],
            [1.0, 0.0, 0.0],
        ])
        M[:3, 3] = [x0 / 1000.0, ys / 1000.0, z0 / 1000.0]
    else:
        length = abs(dz)
        zs = min(z0, z1)
        M[:3, 3] = [x0 / 1000.0, y0 / 1000.0, zs / 1000.0]
    return M, length


def build_model(out_path: str):
    _guid_seq = [0]

    def _det_new_guid():
        _guid_seq[0] += 1
        return ifcopenshell.guid.compress(
            hashlib.md5(f"dc_model_hall_seed000_d000_{_guid_seq[0]}".encode("utf-8")).hexdigest()
        )

    ifcopenshell.guid.new = _det_new_guid

    f = ifcopenshell.api.run("project.create_file", version="IFC4")
    proj = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcProject",
                                name="Meridian Data Center Phase 1")
    proj.GlobalId = det_guid("proj")
    ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "MILLIMETRE"})
    ctx = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body = ifcopenshell.api.run("context.add_context", f, context_type="Model",
                                context_identifier="Body", target_view="MODEL_VIEW", parent=ctx)

    site = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSite", name="Site")
    site.GlobalId = det_guid("site")
    bldg = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuilding",
                                name="Meridian Data Center")
    bldg.GlobalId = det_guid("bldg")
    storey = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcBuildingStorey",
                                  name="Data Hall 1")
    storey.GlobalId = det_guid("storey")
    storey.Elevation = 0.0

    space = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSpace",
                                 predefined_type="INTERNAL", name="Data Hall 1")
    space.GlobalId = det_guid("space:DH1")
    space.LongName = "Data Hall 1"
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=space,
                         matrix=make_matrix(ROOM_W / 2.0, ROOM_D / 2.0, 0.0))
    add_box_geom(f, body, space, ROOM_W, ROOM_D, CLEAR_H)
    add_pset(f, space, "Pset_DCM_Hall", {
        "RoomWidth_mm": ROOM_W,
        "RoomDepth_mm": ROOM_D,
        "ClearHeight_mm": CLEAR_H,
        "PlenumDepth_mm": PLENUM_DEPTH,
        "AccessFloorThickness_mm": ACCESS_FLOOR_THK,
        "MinHeadroom_mm": 2600.0,
        "TilePitch_mm": 600.0,
    })

    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=proj, products=[site])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=site, products=[bldg])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=bldg, products=[storey])
    ifcopenshell.api.run("aggregate.assign_object", f, relating_object=storey, products=[space])

    contained = []

    # 1. Access Floor Panel (35 mm thick, top at ±0, following room outline)
    af = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcSlab",
                              predefined_type="FLOOR", name="Access Floor")
    af.GlobalId = det_guid("slab:AccessFloor")
    af.ObjectType = "AccessFloor"
    af.Tag = "AF-01"
    ifcopenshell.api.run("geometry.edit_object_placement", f, product=af,
                         matrix=make_matrix(ROOM_W / 2.0, ROOM_D / 2.0, -ACCESS_FLOOR_THK))
    add_box_geom(f, body, af, ROOM_W, ROOM_D, ACCESS_FLOOR_THK)
    add_pset(f, af, "Pset_DCM_AccessFloor", {
        "PanelThickness_mm": ACCESS_FLOOR_THK,
        "TopElevation_mm": 0.0,
        "UndersideElevation_mm": -ACCESS_FLOOR_THK,
        "UnderFloorKeepClear_mm": 20.0,
        "TilePitch_mm": 600.0,
    })
    contained.append(af)

    # 2. Structural Columns (600 x 600 x 3600 mm, Z = 0..3600)
    for name, grid_ref, cx, cy in COLUMNS:
        col = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcColumn",
                                   predefined_type="COLUMN", name=name)
        col.GlobalId = det_guid(f"col:{name}")
        col.ObjectType = "StructuralColumn"
        col.Tag = name
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=col,
                             matrix=make_matrix(cx, cy, 0.0))
        add_box_geom(f, body, col, 600.0, 600.0, CLEAR_H)
        add_pset(f, col, "Pset_DCM_Column", {
            "GridLocation": grid_ref,
            "Width_mm": 600.0,
            "Depth_mm": 600.0,
            "Height_mm": CLEAR_H,
        })
        contained.append(col)

    # 3. Server/Distributor Cabinets (128) and In-Row CRAHs (18)
    for row_id, y_cl, facing, west_seq, east_seq in ROW_SPECS:
        yaw = facing_yaw(facing)
        rack_num = 0
        crah_num = 0
        for half_idx, seq in enumerate((west_seq, east_seq)):
            x = ROW_START_X if half_idx == 0 else CA_EAST_X
            for kind, cnt in seq:
                w = BAY_WIDTHS[kind]
                for _ in range(cnt):
                    cx = x + w / 2.0
                    y_sw = y_cl - 600.0
                    if kind in ("C1", "N1"):
                        rack_num += 1
                        tag = f"RACK-{row_id}{rack_num:02d}"
                        rack = ifcopenshell.api.run("root.create_entity", f,
                                                    ifc_class="IfcFurniture",
                                                    predefined_type="USERDEFINED",
                                                    name=tag)
                        rack.GlobalId = det_guid(f"rack:{tag}")
                        rack.ObjectType = "Rack"
                        rack.Tag = tag
                        ifcopenshell.api.run("geometry.edit_object_placement", f, product=rack,
                                             matrix=make_matrix(cx, y_cl, 0.0, yaw))
                        add_box_geom(f, body, rack, w, 1200.0, 2000.0)
                        add_pset(f, rack, "Pset_DCM_Rack", {
                            "Row": row_id,
                            "CabinetType": kind,
                            "Width_mm": w,
                            "Depth_mm": 1200.0,
                            "Height_mm": 2000.0,
                            "RackUnits": 42,
                            "Power_kW": 8.0,
                            "Mass_kg": 1363.0,
                            "Facing": facing,
                            "TileAddress": tile_addr(x, y_sw),
                        })
                        contained.append(rack)
                    elif kind == "CU":
                        crah_num += 1
                        tag = f"CRAH-{row_id}{crah_num:02d}"
                        crah = ifcopenshell.api.run("root.create_entity", f,
                                                    ifc_class="IfcUnitaryEquipment",
                                                    predefined_type="AIRHANDLER",
                                                    name=tag)
                        crah.GlobalId = det_guid(f"crah:{tag}")
                        crah.ObjectType = "CRAH"
                        crah.Tag = tag
                        ifcopenshell.api.run("geometry.edit_object_placement", f, product=crah,
                                             matrix=make_matrix(cx, y_cl, 0.0, yaw))
                        add_box_geom(f, body, crah, 600.0, 1200.0, 2000.0)
                        add_pset(f, crah, "Pset_DCM_CRAH", {
                            "Placement": "IN_ROW",
                            "Row": row_id,
                            "Width_mm": 600.0,
                            "Depth_mm": 1200.0,
                            "Height_mm": 2000.0,
                            "CoolingCapacity_kW": 50.0,
                            "Airflow_m3h": 9000.0,
                            "CHWConnection": "DN50",
                            "Facing": facing,
                            "TileAddress": tile_addr(x, y_sw),
                        })
                        contained.append(crah)
                    x += w

    # 4. Perimeter CRAHs (4)
    for tag, x_sw, y_sw, tile in PERIMETER_CRAHS:
        crah = ifcopenshell.api.run("root.create_entity", f,
                                    ifc_class="IfcUnitaryEquipment",
                                    predefined_type="AIRHANDLER",
                                    name=tag)
        crah.GlobalId = det_guid(f"crah:{tag}")
        crah.ObjectType = "CRAH"
        crah.Tag = tag
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=crah,
                             matrix=make_matrix(x_sw + 600.0, y_sw + 450.0, 0.0, facing_yaw("NORTH")))
        add_box_geom(f, body, crah, 1200.0, 900.0, 2000.0)
        add_pset(f, crah, "Pset_DCM_CRAH", {
            "Placement": "PERIMETER",
            "Width_mm": 1200.0,
            "Depth_mm": 900.0,
            "Height_mm": 2000.0,
            "CoolingCapacity_kW": 100.0,
            "Airflow_m3h": 20000.0,
            "CHWConnection": "DN100",
            "Facing": "NORTH",
            "TileAddress": tile,
        })
        contained.append(crah)

    # 5. PDUs (6)
    for tag, row_id, x_sw, y_sw, facing, tile in PDUS:
        pdu = ifcopenshell.api.run("root.create_entity", f,
                                   ifc_class="IfcElectricDistributionBoard",
                                   predefined_type="DISTRIBUTIONBOARD",
                                   name=tag)
        pdu.GlobalId = det_guid(f"pdu:{tag}")
        pdu.ObjectType = "PDU"
        pdu.Tag = tag
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=pdu,
                             matrix=make_matrix(x_sw + 762.0 / 2.0, y_sw + 813.0 / 2.0,
                                                0.0, facing_yaw(facing)))
        add_box_geom(f, body, pdu, 762.0, 813.0, 1959.0)
        add_pset(f, pdu, "Pset_DCM_PDU", {
            "RowServed": row_id,
            "Width_mm": 762.0,
            "Depth_mm": 813.0,
            "Height_mm": 1959.0,
            "Rating_kVA": 225.0,
            "DedicatedSpaceAbove_mm": 1800.0,
            "WorkingClearanceFront_mm": 900.0,
            "Facing": facing,
            "TileAddress": tile,
        })
        contained.append(pdu)

    # 6. Cold-Aisle Containment Roofs (4) & End Doors (8)
    for aisle_name, y_cl, spans in CONTAINMENT_AISLES:
        door_idx = 0
        for side_idx, (x0, x1) in enumerate(spans):
            side = "W" if side_idx == 0 else "E"
            rname = f"{aisle_name}-ROOF-{side}"
            roof = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcCovering",
                                        predefined_type="CEILING", name=rname)
            roof.GlobalId = det_guid(f"cac:{rname}")
            roof.ObjectType = "ContainmentRoof"
            roof.Tag = rname
            ifcopenshell.api.run("geometry.edit_object_placement", f, product=roof,
                                 matrix=make_matrix((x0 + x1) / 2.0, y_cl, 2000.0))
            add_box_geom(f, body, roof, x1 - x0, 1400.0, 55.5)
            add_pset(f, roof, "Pset_DCM_Containment", {
                "Aisle": aisle_name,
                "ElementRole": "RoofPanel",
                "RoofWidth_mm": 1400.0,
                "RoofThickness_mm": 55.5,
                "RoofUnderside_mm": 2000.0,
            })
            contained.append(roof)

            for dx_center in (x0 - 30.0, x1 + 30.0):
                door_idx += 1
                dname = f"{aisle_name}-DOOR-{door_idx}"
                door = ifcopenshell.api.run("root.create_entity", f, ifc_class="IfcDoor",
                                            predefined_type="DOOR", name=dname)
                door.GlobalId = det_guid(f"cac:{dname}")
                door.ObjectType = "ContainmentDoor"
                door.Tag = dname
                door.OverallWidth = 1200.0
                door.OverallHeight = 2055.5
                ifcopenshell.api.run("geometry.edit_object_placement", f, product=door,
                                     matrix=make_matrix(dx_center, y_cl, 0.0))
                add_box_geom(f, body, door, 60.0, 1200.0, 2055.5)
                add_pset(f, door, "Pset_DCM_Containment", {
                    "Aisle": aisle_name,
                    "ElementRole": "EndDoor",
                    "DoorThickness_mm": 60.0,
                    "DoorHeight_mm": 2055.5,
                })
                contained.append(door)

    # 7. Sprinkler Heads: 63 Ceiling + 16 In-Aisle
    spr_idx = 0
    for y in SPRINKLER_CEIL_YS:
        for x in SPRINKLER_CEIL_XS:
            spr_idx += 1
            ax, ay = SPRINKLER_RELOC.get((x, y), (x, y))
            tag = f"SPR-C{spr_idx:02d}"
            spr = ifcopenshell.api.run("root.create_entity", f,
                                       ifc_class="IfcFireSuppressionTerminal",
                                       predefined_type="SPRINKLER", name=tag)
            spr.GlobalId = det_guid(f"spr:{tag}")
            spr.ObjectType = "CeilingSprinkler"
            spr.Tag = tag
            ifcopenshell.api.run("geometry.edit_object_placement", f, product=spr,
                                 matrix=make_matrix(ax, ay, 3574.6))
            add_cyl_z_geom(f, body, spr, 30.0, 25.4)
            add_pset(f, spr, "Pset_DCM_Sprinkler", {
                "Location": "Ceiling",
                "DeflectorElevation_mm": 3574.6,
                "KeepClearBelow_mm": 460.0,
                "HazardClass": "OH1",
            })
            contained.append(spr)

    aisle_idx = 0
    for aisle_name, y_cl, _ in CONTAINMENT_AISLES:
        for ax in IN_AISLE_XS:
            aisle_idx += 1
            tag = f"SPR-A{aisle_idx:02d}"
            spr = ifcopenshell.api.run("root.create_entity", f,
                                       ifc_class="IfcFireSuppressionTerminal",
                                       predefined_type="SPRINKLER", name=tag)
            spr.GlobalId = det_guid(f"spr:{tag}")
            spr.ObjectType = "InAisleSprinkler"
            spr.Tag = tag
            ifcopenshell.api.run("geometry.edit_object_placement", f, product=spr,
                                 matrix=make_matrix(ax, y_cl, 1890.0))
            add_cyl_z_geom(f, body, spr, 30.0, 110.0)
            add_pset(f, spr, "Pset_DCM_Sprinkler", {
                "Location": "InAisle",
                "Aisle": aisle_name,
                "DeflectorElevation_mm": 1890.0,
                "KeepClearBelow_mm": 460.0,
                "HazardClass": "OH1",
            })
            contained.append(spr)

    # 8. Routed MEP Services
    # 8a. Power Busway (BW-1): 128 W x 147 H mm, Overhead Z = +2850 mm
    for idx, (x0, y0, z0, x1, y1, z1) in enumerate(BUSWAY_SEGMENTS, start=1):
        tag = f"BW-1-SEG-{idx:03d}"
        seg = ifcopenshell.api.run("root.create_entity", f,
                                   ifc_class="IfcCableCarrierSegment",
                                   predefined_type="USERDEFINED", name=tag)
        seg.GlobalId = det_guid(f"mep:{tag}")
        seg.ObjectType = "Busway"
        seg.Tag = tag
        w_mm, h_mm = 128.0, 147.0
        horiz_x = abs(x1 - x0) >= abs(y1 - y0)
        dx = abs(x1 - x0) if horiz_x else w_mm
        dy = w_mm if horiz_x else abs(y1 - y0)
        cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=seg,
                             matrix=make_matrix(cx, cy, z0 - h_mm / 2.0))
        add_box_geom(f, body, seg, dx, dy, h_mm)
        add_pset(f, seg, "Pset_DCM_MEP", {
            "Service": "Busway",
            "SystemMark": "BW-1",
            "Width_mm": w_mm,
            "Height_mm": h_mm,
            "CentreElevation_mm": float(z0),
            "BottomElevation_mm": float(z0 - h_mm / 2.0),
            "TopElevation_mm": float(z0 + h_mm / 2.0),
            "Length_mm": float(abs(x1 - x0) + abs(y1 - y0)),
            "Zone": "Overhead",
            "MaxSupportSpacing_mm": 1500.0,
        })
        contained.append(seg)

    # 8b. Telecom Cable Tray (CT-1): 683 W x 127 H mm, Under-Floor Z = -220 mm
    for idx, (x0, y0, z0, x1, y1, z1) in enumerate(CABLE_TRAY_SEGMENTS, start=1):
        tag = f"CT-1-SEG-{idx:03d}"
        seg = ifcopenshell.api.run("root.create_entity", f,
                                   ifc_class="IfcCableCarrierSegment",
                                   predefined_type="CABLETRAYSEGMENT", name=tag)
        seg.GlobalId = det_guid(f"mep:{tag}")
        seg.ObjectType = "CableTray"
        seg.Tag = tag
        w_mm, h_mm = 683.0, 127.0
        horiz_x = abs(x1 - x0) >= abs(y1 - y0)
        dx = abs(x1 - x0) if horiz_x else w_mm
        dy = w_mm if horiz_x else abs(y1 - y0)
        cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=seg,
                             matrix=make_matrix(cx, cy, z0 - h_mm / 2.0))
        add_box_geom(f, body, seg, dx, dy, h_mm)
        add_pset(f, seg, "Pset_DCM_MEP", {
            "Service": "CableTray",
            "SystemMark": "CT-1",
            "Width_mm": w_mm,
            "Height_mm": h_mm,
            "NominalWidth_mm": 610.0,
            "CentreElevation_mm": float(z0),
            "BottomElevation_mm": float(z0 - h_mm / 2.0),
            "TopElevation_mm": float(z0 + h_mm / 2.0),
            "Length_mm": float(abs(x1 - x0) + abs(y1 - y0)),
            "Zone": "UnderFloor",
        })
        contained.append(seg)

    # 8c. Chilled-Water Pipe (CHW-1): DN100 steel (OD 114.3 mm bare, 25.4 mm insulation), Under-Floor Z = -580 mm
    for idx, (x0, y0, z0, x1, y1, z1) in enumerate(CHW_PIPE_SEGMENTS, start=1):
        tag = f"CHW-1-SEG-{idx:03d}"
        seg = ifcopenshell.api.run("root.create_entity", f,
                                   ifc_class="IfcPipeSegment",
                                   predefined_type="RIGIDSEGMENT", name=tag)
        seg.GlobalId = det_guid(f"mep:{tag}")
        seg.ObjectType = "ChilledWaterPipe"
        seg.Tag = tag
        bare_od = 114.3
        ins_thk = 25.4
        M, length = make_pipe_matrix(x0, y0, z0, x1, y1, z1)
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=seg, matrix=M)
        add_cyl_z_geom(f, body, seg, bare_od / 2.0, length)
        add_pset(f, seg, "Pset_DCM_MEP", {
            "Service": "ChilledWaterPipe",
            "SystemMark": "CHW-1",
            "NominalDiameter": "DN100",
            "BareOD_mm": bare_od,
            "InsulationThickness_mm": ins_thk,
            "InsulatedOD_mm": 168.3,
            "CentreElevation_mm": float(z0),
            "BottomInsulatedElevation_mm": float(z0 - bare_od / 2.0 - ins_thk),
            "TopInsulatedElevation_mm": float(z0 + bare_od / 2.0 + ins_thk),
            "Length_mm": float(length),
            "Zone": "UnderFloor",
        })
        contained.append(seg)

    ifcopenshell.api.run("spatial.assign_container", f, relating_structure=storey,
                         products=contained)
    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    f.write(out_path)


if __name__ == "__main__":
    build_model(OUT_PATH)
