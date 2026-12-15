"""MCP run_python_code snippet: non-blocking solver status check."""
import json

info = {"setups": {}, "running_simulations": []}
for s in hfss.setups:
    info["setups"][s.name] = {
        "is_solved": s.is_solved,
        "sweeps": {sw.name: sw.is_solved for sw in s.sweeps},
    }
try:
    info["running_simulations"] = list(odesktop.GetRunningSimulations())
except Exception as exc:
    info["running_simulations_error"] = str(exc)
result = json.dumps(info, ensure_ascii=False, indent=2)
