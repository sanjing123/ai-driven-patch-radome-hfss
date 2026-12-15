"""MCP run_python_code snippet: enumerate native report solution identifiers."""
import json

out = {}
for cat in ("Modal Solution Data", "Far Fields", "Antenna Parameters"):
    try:
        out[cat] = list(hfss.post.available_report_solutions(cat))
    except Exception as exc:
        out[cat] = "ERROR: " + str(exc)
for attr in ("GetAvailableSolutions",):
    try:
        out["native_modal"] = list(hfss.post.oreportsetup.GetAvailableSolutions("Modal Solution Data"))
    except Exception as exc:
        out["native_modal_error"] = str(exc)
result = json.dumps(out, ensure_ascii=False, indent=2)
