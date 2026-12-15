"""MCP run_python_code: cosmetic-only cutaway visibility for Stage 3 model screenshot."""
dome_view = hfss.modeler["dome"]
dome_view.color = (50, 150, 225)
dome_view.transparency = 0.72
hfss.modeler.fit_all()
hfss.save_project()
result = "Stage 3 model view prepared; dome material remains Radome_Equivalent_Dk3p2_Df0p008."
