"""MCP run_python_code snippet: broad and band-focused frequency sweeps."""
import json

setup_name = "Setup_Adaptive_9p4GHz"
overview = hfss.create_linear_count_sweep(
    setup=setup_name,
    unit="GHz",
    start_frequency=9.1,
    stop_frequency=9.7,
    num_of_freq_points=121,
    name="Sweep_9p1_9p7_Overview",
    save_fields=False,
    save_rad_fields=False,
    sweep_type="Interpolating",
    interpolation_tol=0.1,
    interpolation_max_solutions=250,
)
fine = hfss.create_linear_count_sweep(
    setup=setup_name,
    unit="GHz",
    start_frequency=9.3,
    stop_frequency=9.5,
    num_of_freq_points=81,
    name="Sweep_9p3_9p5_Fine",
    save_fields=False,
    save_rad_fields=False,
    sweep_type="Interpolating",
    interpolation_tol=0.05,
    interpolation_max_solutions=250,
)
hfss.save_project()

def sweep_dict(s):
    keys = ["Type", "RangeStart", "RangeEnd", "RangeCount", "InterpTolerance", "InterpMaxSolns", "SaveFields"]
    return {"name": s.name, "props": {k: s.props[k] for k in keys if k in s.props}}

result = json.dumps({"sweeps": [sweep_dict(overview), sweep_dict(fine)]}, ensure_ascii=False, indent=2)
