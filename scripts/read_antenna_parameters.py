"""MCP run_python_code snippet: 9.4 GHz antenna-parameter table from final adaptive mesh."""
import json
import math
from pathlib import Path

names = [
    "PeakDirectivity", "PeakGain", "PeakRealizedGain", "BeamArea",
    "RadiatedPower", "AcceptedPower", "IncidentPower",
    "RadiationEfficiency", "TotalEfficiency", "MaxU", "FrontToBackRatio",
]
report_antenna = hfss.post.reports_by_category.antenna_parameters(
    expressions=names,
    setup=hfss.nominal_adaptive,
    infinite_sphere="3D",
)
data = report_antenna.get_solution_data()
out = {"setup": hfss.nominal_adaptive, "expressions": list(data.expressions) if data else [], "values": {}, "keys": []}
if data:
    for name in names:
        try:
            vals = data.get_expression_data(name, formula="real")[1]
            out["values"][name] = [float(v) for v in list(vals)] if hasattr(vals, "__len__") and not isinstance(vals, str) else float(vals)
        except Exception as exc:
            out["values"][name] = "ERROR: " + str(exc)
    for name in ("PeakDirectivity", "PeakGain", "PeakRealizedGain"):
        if isinstance(out["values"].get(name), list) and len(out["values"][name]) == 1:
            out["values"][name] = float(out["values"][name][0])
    raw_gain = out["values"].get("PeakRealizedGain")
    raw_dir = out["values"].get("PeakDirectivity")
    raw_gain_ieee = out["values"].get("PeakGain")
    rad_eff = out["values"].get("RadiationEfficiency")
    tot_eff = out["values"].get("TotalEfficiency")
    def first_number(value):
        if isinstance(value, (list, tuple)) and len(value) == 1:
            value = value[0]
        return float(value) if isinstance(value, (int, float)) else None

    out["converted"] = {
        "PeakDirectivity_dBi": 10 * math.log10(first_number(raw_dir)) if first_number(raw_dir) is not None else None,
        "PeakGain_dBi": 10 * math.log10(first_number(raw_gain_ieee)) if first_number(raw_gain_ieee) is not None else None,
        "PeakRealizedGain_dBi": 10 * math.log10(first_number(raw_gain)) if first_number(raw_gain) is not None else None,
        "RadiationEfficiency_percent": 100 * first_number(rad_eff) if first_number(rad_eff) is not None else None,
        "TotalEfficiency_percent": 100 * first_number(tot_eff) if first_number(tot_eff) is not None else None,
        "power_balance_radiated_minus_accepted_W_per_W_incident": (
            float(out["values"].get("RadiatedPower", [0])[0] - out["values"].get("AcceptedPower", [0])[0])
            if isinstance(out["values"].get("RadiatedPower"), list) and isinstance(out["values"].get("AcceptedPower"), list)
            else None
        ),
    }
path = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results\antenna_parameters_9p4GHz.json")
out["source_note"] = "Raw HFSS Antenna Parameters; gain/directivity are linear power ratios, converted above to dBi. Efficiencies are ratios converted above to percent."
path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
result = json.dumps({"path": str(path), "raw": out["values"], "converted": out["converted"]}, ensure_ascii=False, indent=2)
