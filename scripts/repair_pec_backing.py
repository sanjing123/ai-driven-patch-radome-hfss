"""MCP run_python_code snippet: replace faulty cap clone with an explicit PEC backing box."""
import json

# Remove the duplicate port inherited by the cloned sheet and the bad cap itself.
for boundary in list(hfss.boundaries):
    if boundary.name == "WavePort_Feed_50ohm1":
        boundary.delete()
if hfss.modeler.does_object_exists("PortSheet_Feed1"):
    hfss.modeler.delete(["PortSheet_Feed1"])

# Covers the full 24.5 mm x 8 mm port aperture, immediately behind x=-20 mm.
pec_backing = hfss.modeler.create_box(
    origin=["-21.4mm", "-12.25mm", "0mm"],
    sizes=["1.4mm", "24.5mm", "8mm"],
    name="PEC_PortBacking",
    material="pec",
    color=(120, 120, 120),
)
hfss.save_project()

boundaries = []
for boundary in hfss.boundaries:
    boundaries.append({"name": boundary.name, "type": boundary.type})
result = json.dumps({
    "cap": {"name": pec_backing.name, "type": pec_backing.object_type, "material": pec_backing.material_name, "bbox_mm": pec_backing.bounding_box},
    "objects": list(hfss.modeler.object_names),
    "boundaries": boundaries,
}, ensure_ascii=False, indent=2)
