"""MCP run_python_code snippet: adaptive HFSS setup at 9.4 GHz."""
import json

setup = hfss.create_setup(
    name="Setup_Adaptive_9p4GHz",
    setup_type="HFSSDriven",
    Frequency="9.4GHz",
    MaximumPasses=20,
    MaxDeltaS=0.02,
    MinimumConvergedPasses=2,
    PercentRefinement=30,
)
hfss.save_project()

keys = ["Frequency", "MaximumPasses", "MaxDeltaS", "MinimumConvergedPasses", "PercentRefinement", "BasisOrder"]
result = json.dumps({
    "name": setup.name,
    "props": {key: setup.props[key] for key in keys if key in setup.props},
}, ensure_ascii=False, indent=2)
