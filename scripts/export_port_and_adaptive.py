"""MCP run_python_code snippet: save exact adaptive-frequency S11 and port-mode data."""
from pathlib import Path
import json
import math

sdata = hfss.post.get_solution_data(
    expressions="S(1,1)",
    setup_sweep_name=hfss.nominal_adaptive,
    report_category="Modal Solution Data",
    domain="Sweep",
)
_, re = sdata.get_expression_data("S(1,1)", formula="real")
_, im = sdata.get_expression_data("S(1,1)", formula="imag")
re0 = float(list(re)[0]); im0 = float(list(im)[0])
s11 = {"real": re0, "imag": im0, "magnitude": math.hypot(re0, im0), "dB": 20*math.log10(max(math.hypot(re0, im0), 1e-15))}

def modal(expr):
    d = hfss.post.get_solution_data(expressions=expr, setup_sweep_name=hfss.nominal_adaptive, report_category="Modal Solution Data", domain="Sweep")
    _, r = d.get_expression_data(expr, formula="real")
    _, i = d.get_expression_data(expr, formula="imag")
    return {"real": float(list(r)[0]), "imag": float(list(i)[0])}

record = {
    "frequency_GHz": 9.4,
    "adaptive_complex_Gamma": s11,
    "port_mode_1": {
        "renormalized_Zo_ohm": modal("Zo(WavePort_Feed_50ohm)"),
        "effective_epsilon": modal("Epsilon(WavePort_Feed_50ohm)"),
        "propagation_constant_gamma_per_m": modal("Gamma(WavePort_Feed_50ohm)"),
    },
    "note": "Complex Gamma equals S11 for the single renormalized 50-ohm wave port. Zo is the renormalized report value; Gamma is HFSS modal propagation constant alpha+j*beta in Np/m and rad/m.",
}
path = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results\port_mode_and_adaptive_S11_9p4GHz.json")
path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
result = json.dumps({"path": str(path), **record}, ensure_ascii=False, indent=2)
