"""MCP run_python_code: bind the isolated Stage 3 project and rename its design."""
import json
from ansys.aedt.core import Hfss

hfss = Hfss(
    project="Patch_Radome_WithDome",
    design="A0_Patch_NoRadome",
    version="2023.1",
    port=aedt_port,
    new_desktop=False,
    close_on_exit=False,
)
before = {"project": hfss.project_file, "design": hfss.design_name, "projects": list(desktop.project_list)}
renamed = hfss.rename_design("A1_Patch_WithDome", save=True)
hfss.save_project()
result = json.dumps({"before": before, "renamed": renamed, "after": {"project": hfss.project_file, "design": hfss.design_name}}, ensure_ascii=False, indent=2)
