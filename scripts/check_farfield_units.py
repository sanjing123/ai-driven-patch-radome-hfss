"""MCP run_python_code snippet: inspect far-field expression units and sample values."""
import json

variations = {"Theta": ["All"], "Phi": ["0deg"], "Freq": ["9.4GHz"]}
d = hfss.post.get_solution_data(
    expressions=["GainTotal", "GainTheta", "GainPhi", "RealizedGainTotal", "RealizedGainTheta", "RealizedGainPhi", "GainCoPolar", "GainCrossPolar", "dB(GainTotal)", "dB(RealizedGainTotal)"],
    setup_sweep_name=hfss.nominal_adaptive,
    domain="Sweep",
    variations=variations,
    primary_sweep_variable="Theta",
    report_category="Far Fields",
    context="3D",
)
out = {"expressions": list(d.expressions), "units_data": {str(k): str(v) for k, v in d.units_data.items()}, "units_sweeps": {str(k): str(v) for k, v in d.units_sweeps.items()}, "samples": {}}
for expr in list(d.expressions):
    try:
        x, y = d.get_expression_data(expr, formula="real")
        out["samples"][expr] = {str(float(a)): float(b) for a, b in zip(x, y) if round(float(a)) in (0, 34, 36, 90, 180)}
    except Exception as exc:
        out["samples"][expr] = "ERROR: " + str(exc)
result = json.dumps(out, ensure_ascii=False, indent=2)
