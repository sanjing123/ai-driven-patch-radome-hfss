"""MCP run_python_code snippet: bind PyAEDT application handle after reopening project."""
import json
from ansys.aedt.core import Hfss

hfss = Hfss(
    project="Patch_Radome_Stage1",
    design="A0_Patch_NoRadome",
    version="2023.1",
    port=aedt_port,
    new_desktop=False,
    close_on_exit=False,
)
setup = hfss.setups[0]
result = json.dumps({
    "project": hfss.project_file,
    "design": hfss.design_name,
    "solution_type": hfss.solution_type,
    "setup_names": list(hfss.setup_names),
    "is_solved_after_reopen": setup.is_solved,
    "sweeps_after_reopen": {s.name: s.is_solved for s in setup.sweeps},
    "variables_after_reopen": {k: hfss[k] for k in ("Lg", "Wg", "h_sub", "t_cu", "Lp", "Wp", "wf", "D_inset", "G_slot")},
}, ensure_ascii=False, indent=2)
