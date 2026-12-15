"""MCP run_python_code snippet: inspect air region and boundary assignments."""
import json

objects = {}
for name in list(hfss.modeler.object_names):
    obj = hfss.modeler[name]
    entry = {
        "type": obj.object_type,
        "material": obj.material_name,
        "bbox_mm": obj.bounding_box,
    }
    for attr in ("volume", "area"):
        try:
            entry[attr] = getattr(obj, attr)
        except Exception:
            pass
    if obj.object_type == "Sheet":
        entry["face_area_mm2"] = obj.faces[0].area
    objects[name] = entry

boundaries = {}
for boundary in hfss.boundaries:
    boundaries[boundary.name] = {
        "type": boundary.type,
        "props": {k: str(v) for k, v in dict(boundary.props).items()},
    }

hfss.save_project()
result = json.dumps({"objects": objects, "boundaries": boundaries}, ensure_ascii=False, indent=2)
