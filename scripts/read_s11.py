"""MCP run_python_code snippet: read both solved S11 sweeps and summarize."""
import json
import numpy as np

def read_sweep(sweep_name):
    data = hfss.post.get_solution_data(
        expressions="S(1,1)",
        setup_sweep_name=f"Setup_Adaptive_9p4GHz : {sweep_name}",
        domain="Sweep",
        report_category="Modal Solution Data",
    )
    if not data:
        raise RuntimeError(f"No solution data for {sweep_name}")
    x, y = data.get_expression_data("S(1,1)", formula="db20")
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.max() > 1e6:
        x = x / 1e9
    return x, y

out = {}
for sweep_name in ("Sweep_9p1_9p7_Overview", "Sweep_9p3_9p5_Fine"):
    f, s11 = read_sweep(sweep_name)
    band = (f >= 9.3 - 1e-9) & (f <= 9.5 + 1e-9)
    imin = int(np.argmin(s11))
    out[sweep_name] = {
        "count": len(f),
        "f_first_GHz": float(f[0]),
        "f_last_GHz": float(f[-1]),
        "f_min_GHz": float(f[imin]),
        "S11_min_dB": float(s11[imin]),
        "worst_S11_9p3_9p5_dB": float(np.max(s11[band])),
        "S11_at_9p4_dB": float(np.interp(9.4, f, s11)),
        "points": [[round(float(a), 6), round(float(b), 5)] for a, b in zip(f, s11)],
    }
result = json.dumps(out, ensure_ascii=False, indent=2)
