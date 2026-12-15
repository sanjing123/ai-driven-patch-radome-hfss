"""MCP run_python_code: collect A1 S11, antenna parameters, far fields, convergence, inventory."""
from pathlib import Path
import json

source_dir = Path(r"D:\AEDT_project\tianxian\scripts")
old_root = r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline"
new_root = r"D:\AEDT_project\tianxian\patch_radome_lab\03_with_radome"
collected = {}

def run_adapted(filename, globals_override=None):
    code = (source_dir / filename).read_text(encoding="utf-8").replace(old_root, new_root)
    ns = globals()
    if globals_override:
        ns.update(globals_override)
    exec(compile(code, str(source_dir / filename), "exec"), ns)
    return ns.get("result")

collected["s11"] = run_adapted("archive_current.py", {"ITERATION_LABEL": "A1_Patch_WithDome_final"})
collected["antenna_parameters"] = run_adapted("read_antenna_parameters.py")
collected["port_mode"] = run_adapted("export_port_and_adaptive.py")
collected["patterns"] = run_adapted("extract_patterns.py")
collected["full360_patterns"] = run_adapted("extract_full_plane_patterns.py")
collected["convergence"] = run_adapted("read_convergence.py")
collected["inventory"] = run_adapted("final_inventory.py")
result = json.dumps(collected, ensure_ascii=False, indent=2)
