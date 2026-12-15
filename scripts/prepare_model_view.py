"""MCP run_python_code snippet: cosmetic display settings and fit the saved model view."""
try:
    hfss.modeler["RadiatingSurface"].transparency = 0.92
    hfss.modeler["PEC_PortBacking"].transparency = 0.72
except Exception:
    pass
hfss.modeler.fit_all()
hfss.save_project()
result = "Model view fitted and project saved."
