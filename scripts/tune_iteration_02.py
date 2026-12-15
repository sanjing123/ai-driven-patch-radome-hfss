"""MCP run_python_code snippet: iteration 02, shift the matched response into band."""
import json

ITERATION_LABEL = "02_length_Lp10p33"
hfss["Lp"] = "10.33mm"
hfss.save_project()

obj = hfss.modeler["Patch_Radiating"]
result = json.dumps({
    "variables": {k: hfss[k] for k in ("Lp", "Wp", "wf", "D_inset", "G_slot")},
    "conductor_bbox_mm": obj.bounding_box,
    "conductor_volume_mm3": obj.volume,
    "setup_solved_after_edit": hfss.setups[0].is_solved,
}, ensure_ascii=False, indent=2)
