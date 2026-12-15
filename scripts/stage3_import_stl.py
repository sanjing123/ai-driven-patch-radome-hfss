"""MCP run_python_code: import the actual Stage 2 binary STL into the A1 copy."""
import json
from pathlib import Path

stl_path = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\02_sculta_radome\dome.stl")
before_names = set(hfss.modeler.object_names)
imported = hfss.import_3d_cad(
    input_file=stl_path,
    healing=False,
    refresh_all_ids=True,
    import_materials=False,
    create_lightweight_part=False,
    group_by_assembly=False,
    create_group=False,
    separate_disjoints_lumped_object=False,
    import_free_surfaces=False,
    point_coincidence_tolerance=1e-6,
    reduce_stl=False,
    merge_planar_faces=False,
    input_file_unit="mm",
)
new_names = [n for n in hfss.modeler.object_names if n not in before_names]
if len(new_names) != 1:
    raise RuntimeError(f"Expected exactly one imported dome solid, got {new_names}")
dome_obj = hfss.modeler[new_names[0]]
before_move = list(dome_obj.bounding_box)
volume_before = float(dome_obj.volume)
# Imported local STL units interpreted as mm; shift entire dome +0.5 mm in Z.
move_ok = hfss.modeler.move(dome_obj.name, [0.0, 0.0, 0.5])
dome_obj = hfss.modeler[dome_obj.name]
hfss.save_project()
result = json.dumps({
    "imported": imported,
    "new_object_names": new_names,
    "object": {"name": dome_obj.name, "type": dome_obj.object_type, "material_initial": dome_obj.material_name, "bbox_before_move_mm": before_move, "bbox_after_move_mm": list(dome_obj.bounding_box), "volume_before_move_mm3": volume_before, "volume_after_move_mm3": float(dome_obj.volume)},
    "move_ok": move_ok,
    "design": hfss.design_name,
}, ensure_ascii=False, indent=2)
