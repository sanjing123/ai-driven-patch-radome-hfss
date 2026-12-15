"""MCP run_python_code snippet: export adaptive-pass and interpolating-sweep diagnostics."""
import json
from datetime import datetime, timedelta

setup = hfss.setups[0]
profiles = setup.get_profile()
final_key = next(k for k in profiles.keys() if "Lp='10.33mm'" in k)
profile = profiles[final_key]
adaptive = profile.adaptive_pass

def scalar(v):
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    if isinstance(v, timedelta):
        return str(v)
    return str(v)

passes = []
for name, step in adaptive.steps.items():
    entry = {"step": name}
    for key, value in step.__dict__.items():
        if not key.startswith("_") and key not in ("steps", "start_time", "stop_time"):
            entry[key.lstrip("_")] = scalar(value)
    if hasattr(step, "num_tets"):
        entry["num_tets"] = scalar(step.num_tets)
    passes.append(entry)

sweeps = {}
for name, sw in profile.frequency_sweeps.items():
    sweeps[name] = {
        "sweep_type": str(getattr(sw, "sweep_type", None)),
        "converged": scalar(getattr(sw, "converged", None)),
        "s_matrix_error": scalar(getattr(sw, "s_matrix_error", None)),
        "passivity_error": scalar(getattr(sw, "passivity_error", None)),
        "frequency_basis_GHz": [float(q.value) if hasattr(q, "value") else str(q) for q in getattr(sw, "frequency_basis", [])],
    }

record = {
    "profile_key": final_key,
    "status": scalar(getattr(profile, "status", None)),
    "num_adaptive_passes": profile.num_adaptive_passes,
    "real_time": str(profile.real_time()),
    "cpu_time": str(profile.cpu_time()),
    "max_memory_GB": float(profile.max_memory()),
    "adaptive_passes": passes,
    "frequency_sweeps": sweeps,
}
path = r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results\convergence_adaptive.json"
with open(path, "w", encoding="utf-8") as handle:
    json.dump(record, handle, ensure_ascii=False, indent=2)
result = json.dumps(record, ensure_ascii=False, indent=2)
