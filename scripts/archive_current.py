"""MCP run_python_code snippet: archive the current S11 sweeps and geometry values."""
from datetime import datetime
from pathlib import Path
import json
import numpy as np

label = globals().get("ITERATION_LABEL", "00_initial")
out_dir = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results\iterations")
out_dir.mkdir(parents=True, exist_ok=True)
vars_now = {k: hfss[k] for k in ("Lg", "Wg", "h_sub", "t_cu", "Lp", "Wp", "wf", "D_inset", "G_slot")}

record = {"label": label, "timestamp": datetime.now().isoformat(timespec="seconds"), "variables": vars_now, "sweeps": {}}
for sweep_name in ("Sweep_9p1_9p7_Overview", "Sweep_9p3_9p5_Fine"):
    data = hfss.post.get_solution_data(
        expressions="S(1,1)",
        setup_sweep_name=f"Setup_Adaptive_9p4GHz : {sweep_name}",
        domain="Sweep",
        report_category="Modal Solution Data",
    )
    x, _ = data.get_expression_data("S(1,1)", formula="real")
    _, re = data.get_expression_data("S(1,1)", formula="real")
    _, im = data.get_expression_data("S(1,1)", formula="imag")
    x = np.asarray(x, float)
    if x.max() > 1e6:
        x = x / 1e9
    re = np.asarray(re, float)
    im = np.asarray(im, float)
    gamma = re + 1j * im
    s11_db = 20 * np.log10(np.maximum(np.abs(gamma), 1e-15))
    zin = 50.0 * (1 + gamma) / (1 - gamma)
    band = (x >= 9.3 - 1e-9) & (x <= 9.5 + 1e-9)
    imin = int(np.argmin(s11_db))
    record["sweeps"][sweep_name] = {
        "count": len(x),
        "frequency_GHz": x.tolist(),
        "S11_dB": s11_db.tolist(),
        "Zin_real_ohm": zin.real.tolist(),
        "Zin_imag_ohm": zin.imag.tolist(),
        "summary": {
            "min_S11_dB": float(s11_db[imin]),
            "min_S11_frequency_GHz": float(x[imin]),
            "worst_in_9p3_9p5_dB": float(np.max(s11_db[band])),
            "S11_at_9p4_dB": float(np.interp(9.4, x, s11_db)),
            "Zin_at_9p4_ohm": [float(np.interp(9.4, x, zin.real)), float(np.interp(9.4, x, zin.imag))],
        },
    }

path = out_dir / f"{label}.json"
path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
result = json.dumps({"archive": str(path), "overview_summary": record["sweeps"]["Sweep_9p1_9p7_Overview"]["summary"], "fine_summary": record["sweeps"]["Sweep_9p3_9p5_Fine"]["summary"]}, ensure_ascii=False, indent=2)
