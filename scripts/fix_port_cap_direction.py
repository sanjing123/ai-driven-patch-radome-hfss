"""MCP run_python_code snippet: place the PEC backing on the exterior side (-X)."""
import json

if hfss.modeler.does_object_exists("PortSheet_Feed1"):
    hfss.modeler.delete(["PortSheet_Feed1"])

cap = hfss.modeler["PortSheet_Feed"].clone()
cap_name = cap.name
cap = hfss.modeler.thicken_sheet(cap_name, thickness="1.4mm", both_sides=False)
cap.material_name = "pec"
hfss.save_project()

result = json.dumps({
    "cap": {"name": cap.name, "type": cap.object_type, "material": cap.material_name, "bbox_mm": cap.bounding_box},
    "objects": list(hfss.modeler.object_names),
    "boundaries": [{"name": b.name, "type": b.type} for b in hfss.boundaries],
}, ensure_ascii=False, indent=2)
