"""MCP run_python_code snippet: create HFSS open region with radiation boundary."""
import json

open_region_ok = hfss.create_open_region(frequency="9.4GHz", boundary="Radiation", apply_infinite_ground=False)
hfss.save_project()

region_objects = {}
for name in list(hfss.modeler.object_names):
    obj = hfss.modeler[name]
    region_objects[name] = {
        "type": obj.object_type,
        "material": obj.material_name,
        "bbox_mm": obj.bounding_box,
    }

boundary_info = {}
for boundary in hfss.boundaries:
    boundary_info[boundary.name] = {"type": boundary.type}

result = json.dumps({
    "open_region_ok": open_region_ok,
    "objects": region_objects,
    "boundaries": boundary_info,
}, ensure_ascii=False, indent=2, default=str)
