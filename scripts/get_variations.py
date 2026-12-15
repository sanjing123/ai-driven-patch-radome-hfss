"""MCP run_python_code snippet: inspect nominal adaptive variations and port modal data."""
import json

variations = dict(hfss.available_variations.nominal_values)
out = {"variations": {k: str(v) for k, v in variations.items()}}

for expr in ("Zo(WavePort_Feed_50ohm)", "Epsilon(WavePort_Feed_50ohm)", "Gamma(WavePort_Feed_50ohm)"):
    try:
        d = hfss.post.get_solution_data(expressions=expr, setup_sweep_name=hfss.nominal_adaptive, report_category="Modal Solution Data", domain="Sweep")
        out[expr] = {"expressions": list(d.expressions) if d else [], "values": {}}
        if d:
            for formula in ("real", "imag", "magnitude"):
                try:
                    x, y = d.get_expression_data(expr, formula=formula)
                    out[expr]["values"][formula] = [float(v) for v in list(y)]
                except Exception as exc:
                    out[expr]["values"][formula] = "ERROR: " + str(exc)
    except Exception as exc:
        out[expr] = "ERROR: " + str(exc)
result = json.dumps(out, ensure_ascii=False, indent=2)
