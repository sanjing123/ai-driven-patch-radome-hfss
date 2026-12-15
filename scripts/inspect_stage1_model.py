"""MCP run_python_code snippet: read-only model inventory for verification."""
import json

hfss.save_project()

objects = {}
for name in list(hfss.modeler.object_names):
    obj = hfss.modeler[name]
    objects[name] = {
        "type": obj.object_type,
        "material": obj.material_name,
        "bbox_mm": obj.bounding_box,
        "volume_mm3": obj.volume,
        "faces": len(obj.faces),
        "edges": len(obj.edges),
    }

result = json.dumps({
    "project": hfss.project_file,
    "design": hfss.design_name,
    "solution_type": hfss.solution_type,
    "variables": {k: hfss[k] for k in ("Lg", "Wg", "h_sub", "t_cu", "Lp", "Wp", "wf", "D_inset", "G_slot")},
    "objects": objects,
    "boundaries": list(hfss.boundary_setup.boundaries.keys()) if hasattr(hfss, "boundary_setup") else [],
    "setups": list(hfss.setup_names),
}, ensure_ascii=False, indent=2)
