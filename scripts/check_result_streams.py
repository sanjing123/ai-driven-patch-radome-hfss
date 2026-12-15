"""MCP run_python_code snippet: verify which stored sweep stream belongs to the final mesh."""
import json
import numpy as np

setup_now = hfss.setups[0]
out = {"setup_sweeps": [{"name": s.name, "is_solved": s.is_solved} for s in setup_now.sweeps], "streams": {}}
candidates = ["Sweep_9p1_9p7_Overview", "Sweep_9p1_9p7_Overview_2", "Sweep_9p3_9p5_Fine", "Sweep_9p3_9p5_Fine_2"]
for name in candidates:
    try:
        d = hfss.post.get_solution_data(expressions="S(1,1)", setup_sweep_name=f"Setup_Adaptive_9p4GHz : {name}", domain="Sweep", report_category="Modal Solution Data")
        if not d:
            out["streams"][name] = {"available": False}
            continue
        x, y = d.get_expression_data("S(1,1)", formula="db20")
        x = np.asarray(x, float); y = np.asarray(y, float)
        if x.max() > 1e6:
            x = x / 1e9
        i = int(np.argmin(y))
        out["streams"][name] = {"available": True, "count": len(x), "min_dB": float(y[i]), "min_freq_GHz": float(x[i]), "at_9p4_dB": float(np.interp(9.4, x, y))}
    except Exception as exc:
        out["streams"][name] = {"error": str(exc)}
result = json.dumps(out, ensure_ascii=False, indent=2)
