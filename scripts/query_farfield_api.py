"""MCP run_python_code snippet: discover far-field report names for this solved design."""
import json

setup = hfss.setups[0]
profiles = setup.get_profile()
info = {
    "nominal_adaptive": hfss.nominal_adaptive,
    "report_types": list(hfss.post.available_report_types),
    "profile_keys": list(profiles.keys()),
    "profile_types": {str(k): type(profiles[k]).__name__ for k in profiles.keys()},
}
try:
    info["farfield_display_types"] = list(hfss.post.available_display_types("Far Fields"))
    info["farfield_quantities_all"] = list(hfss.post.available_report_quantities(report_category="Far Fields"))
except Exception as exc:
    info["farfield_query_error"] = str(exc)
try:
    info["messages_tail"] = [str(m) for m in list(hfss.messenger.messages)[-20:]]
except Exception as exc:
    info["messages_error"] = str(exc)
result = json.dumps(info, ensure_ascii=False, indent=2)
