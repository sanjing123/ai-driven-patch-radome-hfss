"""MCP run_python_code snippet: export 9.4 GHz E/H principal and cross-polar patterns."""
from pathlib import Path
import json
import numpy as np

base = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results")
expr_map = {
    "RealizedGainTotal": "dB(RealizedGainTotal)",
    "RealizedGainTheta": "dB(RealizedGainTheta)",
    "RealizedGainPhi": "dB(RealizedGainPhi)",
    "GainTotal": "dB(GainTotal)",
    "GainTheta": "dB(GainTheta)",
    "GainPhi": "dB(GainPhi)",
    "GainCoPolar": "dB(GainCoPolar)",
    "GainCrossPolar": "dB(GainCrossPolar)",
}
exprs = list(expr_map.values())
out = {"setup": hfss.nominal_adaptive, "frequency": "9.4GHz", "units": "dBi", "cuts": {}}

for cut_name, phi in (("E_plane_phi0", "0deg"), ("H_plane_phi90", "90deg")):
    variations = {"Theta": ["All"], "Phi": [phi], "Freq": ["9.4GHz"]}
    data = hfss.post.get_solution_data(
        expressions=exprs,
        setup_sweep_name=hfss.nominal_adaptive,
        domain="Sweep",
        variations=variations,
        primary_sweep_variable="Theta",
        report_category="Far Fields",
        context="3D",
    )
    if not data:
        out["cuts"][cut_name] = {"error": "No far-field data returned", "variations": variations}
        continue
    cut = {"expressions": list(data.expressions), "variations": [str(v) for v in data.variations], "series": {}}
    for short_name, expr in expr_map.items():
        try:
            x, y = data.get_expression_data(expr, formula="real")
            x = np.asarray(x, float)
            y = np.asarray(y, float)
            cut["series"][short_name] = {"theta_deg": x.tolist(), "value": y.tolist(), "max": float(np.max(y)), "min": float(np.min(y)), "argmax_theta_deg": float(x[int(np.argmax(y))])}
        except Exception as exc:
            cut["series"][short_name] = "ERROR: " + str(exc)
    out["cuts"][cut_name] = cut

path = base / "farfield_EH_patterns_9p4GHz.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

summary = {"path": str(path), "cuts": {}}
for cut_name, cut in out["cuts"].items():
    if "series" in cut:
        summary["cuts"][cut_name] = {k: {"max": v.get("max"), "argmax_theta_deg": v.get("argmax_theta_deg"), "count": len(v.get("theta_deg", []))} if isinstance(v, dict) else v for k, v in cut["series"].items()}
    else:
        summary["cuts"][cut_name] = cut
result = json.dumps(summary, ensure_ascii=False, indent=2)
