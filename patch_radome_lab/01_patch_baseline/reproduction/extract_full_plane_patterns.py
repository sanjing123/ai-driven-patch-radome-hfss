"""MCP run_python_code: stitch both half-planes into full 360-degree E/H cuts."""
from pathlib import Path
import json
import numpy as np

results_dir = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline\results")
expressions = [
    "dB(RealizedGainTotal)", "dB(RealizedGainTheta)", "dB(RealizedGainPhi)",
    "dB(GainTotal)", "dB(GainTheta)", "dB(GainPhi)",
]

def get_half(phi_deg):
    variations = {"Theta": ["All"], "Phi": [f"{phi_deg}deg"], "Freq": ["9.4GHz"]}
    data = hfss.post.get_solution_data(
        expressions=expressions,
        setup_sweep_name=hfss.nominal_adaptive,
        domain="Sweep",
        variations=variations,
        primary_sweep_variable="Theta",
        report_category="Far Fields",
        context="3D",
    )
    if not data:
        raise RuntimeError(f"No Far Fields data at phi={phi_deg} deg")
    theta = None
    series = {}
    for expr in expressions:
        x, y = data.get_expression_data(expr, formula="real")
        x = np.asarray(x, dtype=float)
        y = np.asarray(y, dtype=float)
        if theta is None:
            theta = x
        elif not np.allclose(theta, x):
            raise RuntimeError("Theta grids differ between expressions")
        series[expr] = y
    return theta, series

record = {
    "frequency_GHz": 9.4,
    "solution": hfss.nominal_adaptive,
    "units": "dBi",
    "angle_convention": "Planar angle 0 deg = +z broadside; increasing angle turns clockwise when 0 is placed at the top of the polar chart.",
    "planes": {},
}

for plane_name, title, half_specs, co_expr, cross_expr in (
    ("E_plane_xz", "E-plane x-z at 9.4 GHz", [(0, "+x"), (180, "-x")], "dB(RealizedGainTheta)", "dB(RealizedGainPhi)"),
    ("H_plane_yz", "H-plane y-z at 9.4 GHz", [(90, "+y"), (270, "-y")], "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"),
):
    rows_by_angle = {}
    half_summary = []
    for phi_deg, half_label in half_specs:
        theta, series = get_half(phi_deg)
        half_summary.append({"phi_deg": phi_deg, "half": half_label, "theta_points": len(theta), "theta_range_deg": [float(theta[0]), float(theta[-1])]})
        for i, th in enumerate(theta):
            # phi=0/90 is the positive transverse half-plane: alpha=theta.
            # phi=180/270 is the opposite half: alpha=360-theta.
            alpha = float(th) if phi_deg in (0, 90) else float((360.0 - th) % 360.0)
            # Close at alpha=360 from the first half rather than duplicating alpha=0.
            if phi_deg in (180, 270) and abs(alpha) < 1e-9:
                continue
            key = round(alpha, 6)
            # The alpha=180 degree back-axis point is shared; retain its first-half sample.
            if key in rows_by_angle:
                continue
            rows_by_angle[key] = {
                "planar_angle_deg": alpha,
                "realized_gain_total_dBi": float(series["dB(RealizedGainTotal)"][i]),
                "realized_gain_co_pol_dBi": float(series[co_expr][i]),
                "realized_gain_cross_pol_dBi": float(series[cross_expr][i]),
                "gain_total_dBi": float(series["dB(GainTotal)"][i]),
                "gain_co_pol_dBi": float(series["dB(GainTheta)" if co_expr.endswith("Theta)") else "dB(GainPhi)"][i]),
                "source_phi_deg": phi_deg,
            }
    curve = [rows_by_angle[k] for k in sorted(rows_by_angle)]
    # Add alpha=360 closure for CSV convenience; plotter uses this explicitly.
    closure = dict(curve[0]); closure["planar_angle_deg"] = 360.0
    record["planes"][plane_name] = {"title": title, "halves": half_summary, "curve": curve, "closure_at_360": closure}

path = results_dir / "farfield_EH_full360_polar_9p4GHz.json"
path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")

summary = {"path": str(path), "planes": {}}
for name, plane in record["planes"].items():
    c = plane["curve"]
    summary["planes"][name] = {
        "points_excluding_closure": len(c),
        "halves": plane["halves"],
        "total_max_dBi": max(x["realized_gain_total_dBi"] for x in c),
        "total_max_angle_deg": max(c, key=lambda x: x["realized_gain_total_dBi"])["planar_angle_deg"],
        "total_min_dBi": min(x["realized_gain_total_dBi"] for x in c),
        "co_max_dBi": max(x["realized_gain_co_pol_dBi"] for x in c),
        "cross_max_dBi": max(x["realized_gain_cross_pol_dBi"] for x in c),
    }
result = json.dumps(summary, ensure_ascii=False, indent=2)
