"""MCP run_python_code snippet: native geometry cross-check for open region."""
import json

rs = hfss.modeler["RadiatingSurface"]
details = {
    "name": rs.name,
    "type": rs.object_type,
    "material": rs.material_name,
    "bbox": rs.bounding_box,
    "volume": rs.volume,
    "model_bbox": hfss.modeler.get_model_bounding_box(),
    "faces_count": len(rs.faces),
    "faces": [],
}
for i, face in enumerate(rs.faces):
    entry = {"index": i, "id": face.id}
    for attr in ("area", "center", "bounding_box", "midpoint"):
        try:
            entry[attr] = getattr(face, attr)
        except Exception as exc:
            entry[attr] = type(exc).__name__ + ": " + str(exc)
    details["faces"].append(entry)
try:
    details["native_bbox"] = hfss.modeler.oeditor.GetObjectBoundingBox("RadiatingSurface")
except Exception as exc:
    details["native_bbox_error"] = str(exc)

result = json.dumps(details, ensure_ascii=False, indent=2, default=str)
