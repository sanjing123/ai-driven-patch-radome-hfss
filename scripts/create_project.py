"""MCP run_python_code snippet: create and persist the Stage 1 HFSS project."""
from pathlib import Path
import inspect
import json

from ansys.aedt.core import Hfss

baseline_dir = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline")
project_path = baseline_dir / "Patch_Radome_Stage1.aedt"

hfss = Hfss(
    project="Patch_Radome_Stage1",
    design="A0_Patch_NoRadome",
    solution_type="Modal",
    version="2023.1",
    port=aedt_port,
    non_graphical=False,
    new_desktop=False,
    close_on_exit=False,
)
hfss.modeler.model_units = "mm"
saved = hfss.save_project(str(project_path), overwrite=True)

result = json.dumps({
    "project": hfss.project_file,
    "design": hfss.design_name,
    "solution_type": hfss.solution_type,
    "model_units": hfss.modeler.model_units,
    "saved": saved,
    "create_rectangle_signature": str(inspect.signature(hfss.modeler.create_rectangle)),
    "modeler_class": type(hfss.modeler).__name__,
    "modeler_has_plane2d": hasattr(hfss.modeler, "plane2d"),
}, ensure_ascii=False, indent=2)
