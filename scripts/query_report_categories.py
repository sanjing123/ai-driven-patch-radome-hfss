"""MCP run_python_code snippet: list HFSS report categories and quantities."""
import json

info = {}
for report_type in ("Far Fields", "Antenna Parameters", "Modal Solution Data"):
    info[report_type] = {}
    try:
        cats = list(hfss.post.available_quantities_categories(report_category=report_type))
    except Exception as exc:
        info[report_type]["categories_error"] = str(exc)
        continue
    for category in cats:
        try:
            qs = list(hfss.post.available_report_quantities(report_category=report_type, quantities_category=category))
            info[report_type][str(category)] = qs
        except Exception as exc:
            info[report_type][str(category)] = "ERROR: " + str(exc)
result = json.dumps(info, ensure_ascii=False, indent=2)
