"""MCP run_python_code snippet: reliability pass with a stricter adaptive criterion."""
import json

setup = hfss.setups[0]
setup.props["MaxDeltaS"] = 0.005
setup.props["MaximumPasses"] = 30
setup.props["MinimumConvergedPasses"] = 2
setup.update()
hfss.save_project()
result = json.dumps({
    "setup": setup.name,
    "Frequency": setup.props["Frequency"],
    "MaxDeltaS": setup.props["MaxDeltaS"],
    "MaximumPasses": setup.props["MaximumPasses"],
    "MinimumConvergedPasses": setup.props["MinimumConvergedPasses"],
    "is_solved_after_edit": setup.is_solved,
}, ensure_ascii=False, indent=2)
