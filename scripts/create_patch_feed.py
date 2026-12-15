"""MCP run_python_code snippet: inset-fed copper patch and microstrip feed."""
import json

patch_obj = hfss.modeler.create_box(
    origin=["-Lp/2", "-Wp/2", "h_sub"],
    sizes=["Lp", "Wp", "t_cu"],
    name="Patch_Radiating",
    material=copper_material,
    color=(255, 140, 35),
    transparency=0.0,
)

# Temporary cutting tools: two symmetric inset notches beside the feed tongue.
slot_top = hfss.modeler.create_box(
    origin=["-Lp/2-0.2mm", "wf/2", "h_sub-0.1mm"],
    sizes=["D_inset+0.2mm", "G_slot", "t_cu+0.2mm"],
    name="Tool_InsetSlot_Top",
    material="vacuum",
)
slot_bottom = hfss.modeler.create_box(
    origin=["-Lp/2-0.2mm", "-wf/2-G_slot", "h_sub-0.1mm"],
    sizes=["D_inset+0.2mm", "G_slot", "t_cu+0.2mm"],
    name="Tool_InsetSlot_Bottom",
    material="vacuum",
)
patch_obj.subtract([slot_top, slot_bottom], keep_originals=False)

feed_obj = hfss.modeler.create_box(
    origin=["-Lg/2", "-wf/2", "h_sub"],
    sizes=["Lg/2-Lp/2+D_inset", "wf", "t_cu"],
    name="Feed_Microstrip",
    material=copper_material,
    color=(255, 140, 35),
    transparency=0.0,
)
# The feed overlaps the central copper tongue by D_inset. Unite to one conductor.
patch_obj.unite([feed_obj])

# Read back the surviving conductor by its stable union name.
conductor = hfss.modeler["Patch_Radiating"]
hfss.save_project()
result = json.dumps({
    "solid_names": list(hfss.modeler.solid_names),
    "sheet_names": list(hfss.modeler.sheet_names),
    "conductor": {
        "name": conductor.name,
        "type": conductor.object_type,
        "material": conductor.material_name,
        "bbox_mm": conductor.bounding_box,
        "volume_mm3": conductor.volume,
    },
    "expected_union_volume_mm3": round(((9.64*12.6 - 2*3.10*1.00) + (20-9.64/2+3.10)*4.9 - 3.10*4.9) * 0.035, 6),
}, ensure_ascii=False, indent=2)
