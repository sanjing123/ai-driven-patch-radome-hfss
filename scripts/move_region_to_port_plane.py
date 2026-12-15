"""MCP run_python_code snippet: put the feed-side radiation plane at x=-20 mm."""
import json

region = hfss.modeler["RadiatingSurface"]
left_face = min(region.faces, key=lambda f: f.center[0])
before = list(left_face.center)
# The outward normal of the left face points toward -X. A negative inward offset
# therefore moves the face toward +X, onto the microstrip launch plane x=-20 mm.
target_x = -20.0
inward_offset = before[0] - target_x
moved = hfss.modeler.move_face([left_face.id], offset=inward_offset)
hfss.save_project()

region_now = hfss.modeler["RadiatingSurface"]
face_after = min(region_now.faces, key=lambda f: f.center[0])
result = json.dumps({
    "moved": moved,
    "inward_offset_mm": inward_offset,
    "left_face_before": before,
    "left_face_after": list(face_after.center),
    "model_bbox_mm": hfss.modeler.get_model_bounding_box(),
    "region_volume_mm3": region_now.volume,
    "boundaries": [{"name": b.name, "type": b.type} for b in hfss.boundaries],
}, ensure_ascii=False, indent=2)
