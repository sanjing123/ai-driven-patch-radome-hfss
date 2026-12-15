"""MCP run_python_code snippet: parameterize and create substrate plus ground."""
import json

parameters = {
    "Lg": "40mm",
    "Wg": "40mm",
    "h_sub": "1.575mm",
    "t_cu": "0.035mm",
    "Lp": "9.64mm",
    "Wp": "12.6mm",
    "wf": "4.9mm",
    "D_inset": "3.10mm",
    "G_slot": "1.00mm",
}
for key, value in parameters.items():
    hfss[key] = value

substrate_obj = hfss.modeler.create_box(
    origin=["-Lg/2", "-Wg/2", "0mm"],
    sizes=["Lg", "Wg", "h_sub"],
    name="Substrate_Rogers5880",
    material=substrate_material,
    color=(35, 160, 115),
    transparency=0.35,
)
ground_obj = hfss.modeler.create_box(
    origin=["-Lg/2", "-Wg/2", "-t_cu"],
    sizes=["Lg", "Wg", "t_cu"],
    name="Ground_Copper",
    material=copper_material,
    color=(184, 115, 51),
    transparency=0.0,
)
hfss.save_project()

result = json.dumps({
    "parameters": {k: hfss[k] for k in parameters},
    "objects": {
        substrate_obj.name: {
            "type": substrate_obj.object_type,
            "material": substrate_obj.material_name,
            "bbox_mm": substrate_obj.bounding_box,
            "volume_mm3": substrate_obj.volume,
        },
        ground_obj.name: {
            "type": ground_obj.object_type,
            "material": ground_obj.material_name,
            "bbox_mm": ground_obj.bounding_box,
            "volume_mm3": ground_obj.volume,
        },
    },
}, ensure_ascii=False, indent=2)
