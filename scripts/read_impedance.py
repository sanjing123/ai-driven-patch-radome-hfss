"""MCP run_python_code snippet: derive complex one-port input impedance from S11."""
import json
import numpy as np

data = hfss.post.get_solution_data(
    expressions="S(1,1)",
    setup_sweep_name="Setup_Adaptive_9p4GHz : Sweep_9p1_9p7_Overview",
    domain="Sweep",
    report_category="Modal Solution Data",
)
fr, _ = data.get_expression_data("S(1,1)", formula="real")
_, re = data.get_expression_data("S(1,1)", formula="real")
_, im = data.get_expression_data("S(1,1)", formula="imag")
fr = np.asarray(fr, float)
if fr.max() > 1e6:
    fr = fr / 1e9
re = np.asarray(re, float)
im = np.asarray(im, float)
gamma = re + 1j * im
zin = 50.0 * (1 + gamma) / (1 - gamma)
rows = []
for f in (9.10, 9.20, 9.30, 9.40, 9.50, 9.60, 9.65, 9.70):
    idx = int(np.argmin(np.abs(fr - f)))
    rows.append({
        "f_GHz": float(fr[idx]),
        "S11_dB": float(20*np.log10(abs(gamma[idx]))),
        "Zin_real_ohm": float(zin[idx].real),
        "Zin_imag_ohm": float(zin[idx].imag),
        "VSWR_50ohm": float((1+abs(gamma[idx]))/(1-abs(gamma[idx]))),
    })
result = json.dumps(rows, ensure_ascii=False, indent=2)
