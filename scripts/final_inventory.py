"""MCP run_python_code snippet: persist final reopened-model inventory and verification evidence."""
from datetime import datetime
from pathlib import Path
import json

setup_now = hfss.setups[0]
objects = {}
for name in list(hfss.modeler.object_names):
    obj = hfss.modeler[name]
    entry = {"type": obj.object_type, "material": obj.material_name, "bbox_mm": [float(v) for v in obj.bounding_box]}
    if name == "RadiatingSurface":
        # AEDT 2023.1 returns a placeholder bbox for a native open-region solid.
        # Its six face centers are exact bounds for this axis-aligned box.
        centers = [f.center for f in obj.faces]
        entry["bbox_mm"] = [min(c[0] for c in centers), min(c[1] for c in centers), min(c[2] for c in centers), max(c[0] for c in centers), max(c[1] for c in centers), max(c[2] for c in centers)]
        entry["bbox_source"] = "Derived from six native face centers; object.bounding_box is a known placeholder for open-region objects."
    if obj.object_type == "Solid":
        entry["volume_mm3"] = float(obj.volume)
    else:
        entry["area_mm2"] = float(obj.faces[0].area)
    objects[name] = entry

boundaries = {}
for boundary in hfss.boundaries:
    boundaries[boundary.name] = {"type": boundary.type, "objects": [str(v) for v in boundary.props.get("Objects", [])]}

inventory = {
    "timestamp": datetime.now().isoformat(timespec="seconds"),
    "aedt_version": "2023.1",
    "project_file": hfss.project_file,
    "design": hfss.design_name,
    "solution_type": hfss.solution_type,
    "model_units": hfss.modeler.model_units,
    "variables": {k: hfss[k] for k in ("Lg", "Wg", "h_sub", "t_cu", "Lp", "Wp", "wf", "D_inset", "G_slot")},
    "objects": objects,
    "model_bbox_mm": [float(v) for v in hfss.modeler.get_model_bounding_box()],
    "boundaries": boundaries,
    "setups": {
        setup_now.name: {
            k: setup_now.props[k]
            for k in ("Frequency", "MaximumPasses", "MaxDeltaS", "MinimumConvergedPasses", "PercentRefinement", "BasisOrder")
        }
    },
    "solved_after_reopen": setup_now.is_solved,
    "sweeps_solved_after_reopen": {s.name: s.is_solved for s in setup_now.sweeps},
}
path = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results\model_inventory.json")
path.write_text(json.dumps(inventory, ensure_ascii=False, indent=2), encoding="utf-8")
result = json.dumps({"path": str(path), "design": hfss.design_name, "model_bbox_mm": inventory["model_bbox_mm"], "setup": inventory["setups"], "solved_after_reopen": inventory["solved_after_reopen"]}, ensure_ascii=False, indent=2)
