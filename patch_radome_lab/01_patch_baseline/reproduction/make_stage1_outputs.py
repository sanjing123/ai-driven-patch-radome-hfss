"""Build the human-readable Stage 1 CSV tables and PNG figures from archived AEDT data."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline")
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
FINAL = RESULTS / "iterations" / "02_length_Lp10p33.json"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_dict_csv(path: Path, rows: list[dict]):
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


archive = read_json(FINAL)
overview = archive["sweeps"]["Sweep_9p1_9p7_Overview"]
fine = archive["sweeps"]["Sweep_9p3_9p5_Fine"]

s11_summary = {}
for key, sweep in (("overview", overview), ("fine_band", fine)):
    rows = []
    for f, s, rr, rx in zip(sweep["frequency_GHz"], sweep["S11_dB"], sweep["Zin_real_ohm"], sweep["Zin_imag_ohm"]):
        gamma = abs((complex(rr, rx) - 50) / (complex(rr, rx) + 50))
        rows.append({
            "frequency_GHz": f"{f:.6f}",
            "S11_dB": f"{s:.8f}",
            "Zin_real_ohm": f"{rr:.8f}",
            "Zin_imag_ohm": f"{rx:.8f}",
            "VSWR_50ohm": f"{(1 + gamma) / max(1 - gamma, 1e-15):.8f}",
        })
    suffix = "9p1_9p7_overview" if key == "overview" else "9p3_9p5_fine"
    write_dict_csv(RESULTS / f"S11_{suffix}.csv", rows)
    f = np.asarray(sweep["frequency_GHz"], float)
    s = np.asarray(sweep["S11_dB"], float)
    mask = (f >= 9.3 - 1e-12) & (f <= 9.5 + 1e-12)
    imin = int(np.argmin(s))
    iworst = int(np.where(mask)[0][np.argmax(s[mask])])
    s11_summary[key] = {
        "points": len(f),
        "frequency_range_GHz": [float(f[0]), float(f[-1])],
        "minimum_S11_dB": float(s[imin]),
        "minimum_frequency_GHz": float(f[imin]),
        "worst_S11_9p3_9p5_dB": float(s[iworst]),
        "worst_S11_frequency_GHz": float(f[iworst]),
        "S11_at_9p4_dB": float(np.interp(9.4, f, s)),
    }

# -10 dB crossings from the full overview sweep.
fo = np.asarray(overview["frequency_GHz"], float)
so = np.asarray(overview["S11_dB"], float)
crossings = []
for i in range(len(fo) - 1):
    if (so[i] + 10) * (so[i + 1] + 10) < 0:
        x = fo[i] + (-10 - so[i]) * (fo[i + 1] - fo[i]) / (so[i + 1] - so[i])
        crossings.append(float(x))
s11_summary["overview"]["minus10dB_crossings_GHz"] = crossings
s11_summary["overview"]["impedance_bandwidth_MHz"] = (crossings[-1] - crossings[0]) * 1000 if len(crossings) >= 2 else None

# S11 figure.
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.titleweight": "bold"})
fig, ax = plt.subplots(figsize=(9.0, 5.2), constrained_layout=True)
ax.axvspan(9.3, 9.5, color="#dff3e4", alpha=0.9, label="Required band 9.3–9.5 GHz")
ax.plot(fo, so, color="#1756a9", lw=2.2, label="HFSS overview sweep (121 pts)")
ax.plot(fine["frequency_GHz"], fine["S11_dB"], color="#e07a1f", lw=1.6, ls="--", label="HFSS fine sweep (81 pts, 2.5 MHz step)")
ax.axhline(-10, color="#b3261e", lw=1.3, ls=":", label="Target S11 = −10 dB")
# Mark minima with the fine-band value where available.
fmin, smin = s11_summary["fine_band"]["minimum_frequency_GHz"], s11_summary["fine_band"]["minimum_S11_dB"]
ax.scatter([fmin], [smin], s=42, color="#e07a1f", edgecolor="white", zorder=5)
ax.annotate(f"Minimum: {smin:.2f} dB\nat {fmin:.4f} GHz", xy=(fmin, smin), xytext=(9.49, -23.0), fontsize=9.2,
            arrowprops={"arrowstyle": "->", "color": "#6b3b12", "lw": 1.0}, color="#5a2d0c", ha="left", va="center")
ax.scatter([9.3], [s11_summary["fine_band"]["worst_S11_9p3_9p5_dB"]], s=34, color="#b3261e", zorder=5)
ax.annotate(f"Band-edge worst: {s11_summary['fine_band']['worst_S11_9p3_9p5_dB']:.2f} dB at 9.30 GHz", xy=(9.3, -13.02), xytext=(9.112, -16.6), fontsize=9.2,
            arrowprops={"arrowstyle": "->", "color": "#8b1a1a", "lw": 1.0}, color="#7a1414")
ax.set_xlim(9.1, 9.7)
ax.set_ylim(-25.0, 0.0)
ax.set_xlabel("Frequency (GHz)")
ax.set_ylabel(r"$S_{11}$ (dB)")
ax.set_title("A0_Patch_NoRadome — Free-Space Input Reflection (Final Tuned Geometry)")
ax.grid(True, alpha=0.28)
ax.legend(loc="lower left", frameon=True, framealpha=0.94, fontsize=8.8)
fig.savefig(FIGURES / "S11_final_9p1_9p7GHz.png", dpi=220)
plt.close(fig)

# Far-field CSV tables and plot.
far = read_json(RESULTS / "farfield_EH_patterns_9p4GHz.json")
series_order = ["RealizedGainTotal", "RealizedGainTheta", "RealizedGainPhi", "GainTotal", "GainTheta", "GainPhi", "GainCoPolar", "GainCrossPolar"]
for cut_name, cut in far["cuts"].items():
    theta = cut["series"]["RealizedGainTotal"]["theta_deg"]
    rows = []
    for i, t in enumerate(theta):
        row = {"theta_deg": f"{t:.3f}"}
        for name in series_order:
            row[f"{name}_dBi"] = f"{cut['series'][name]['value'][i]:.8f}"
        rows.append(row)
    write_dict_csv(RESULTS / f"pattern_{cut_name}_9p4GHz.csv", rows)

fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.9), constrained_layout=True, sharey=True)
for ax, cut_name, title, co in zip(
    axes,
    ("E_plane_phi0", "H_plane_phi90"),
    ("E-plane cut: φ = 0° (x–z plane)", "H-plane cut: φ = 90° (y–z plane)"),
    ("RealizedGainTheta", "RealizedGainPhi"),
):
    cut = far["cuts"][cut_name]["series"]
    t = np.asarray(cut["RealizedGainTotal"]["theta_deg"], float)
    total = np.asarray(cut["RealizedGainTotal"]["value"], float)
    comain = np.asarray(cut[co]["value"], float)
    cross_name = "RealizedGainPhi" if co == "RealizedGainTheta" else "RealizedGainTheta"
    cross = np.asarray(cut[cross_name]["value"], float)
    ax.plot(t, comain, color="#1756a9", lw=2.3, label=f"Co-pol ({'θ' if co.endswith('Theta') else 'φ'} component)")
    ax.plot(t, cross, color="#d95f02", lw=1.9, label=f"Cross-pol ({'φ' if cross_name.endswith('Phi') else 'θ'} component)")
    ax.plot(t, total, color="#222222", lw=1.3, ls="--", label="Realized gain, total")
    ax.axvline(0, color="0.55", lw=0.8, ls=":")
    imax = int(np.argmax(total))
    ax.scatter([t[imax]], [total[imax]], s=35, color="#1756a9", zorder=5)
    ax.annotate(f"Peak: {total[imax]:.2f} dBi\nθ = {t[imax]:.1f}°", xy=(t[imax], total[imax]), xytext=(82, 7.7), fontsize=9.2, ha="left", va="center",
                arrowprops={"arrowstyle": "->", "color": "#274d7d", "lw": 1.0})
    ax.set_title(title)
    ax.set_xlabel("Polar angle θ (deg)")
    ax.set_xlim(0, 180)
    ax.set_xticks(np.arange(0, 181, 30))
    ax.set_ylim(-62, 11)
    ax.grid(True, alpha=0.28)
    ax.legend(loc="lower left", fontsize=8.6, framealpha=0.94)
axes[0].set_ylabel("Realized gain (dBi)")
fig.suptitle("A0_Patch_NoRadome — Realized-Gain Cuts at 9.4 GHz (Final Tuned Geometry)", fontsize=12.5, fontweight="bold")
fig.savefig(FIGURES / "farfield_EH_realized_gain_9p4GHz.png", dpi=220)
plt.close(fig)

# Consolidated numerical summary used by the report.
antenna = read_json(RESULTS / "antenna_parameters_9p4GHz.json")
port = read_json(RESULTS / "port_mode_and_adaptive_S11_9p4GHz.json")
convergence = read_json(RESULTS / "convergence_adaptive.json")
write_dict_csv(
    RESULTS / "convergence_adaptive_passes.csv",
    [{"adaptive_step": p["step"], "frequency_GHz": p.get("freq", ""), "max_mag_delta_S": p.get("delta_s_max", ""), "solver_message": p.get("info", "")} for p in convergence["adaptive_passes"]],
)

tuning_rows = []
for iteration_path in sorted((RESULTS / "iterations").glob("*.json")):
    item = read_json(iteration_path)
    ov = item["sweeps"]["Sweep_9p1_9p7_Overview"]["summary"]
    fi = item["sweeps"]["Sweep_9p3_9p5_Fine"]["summary"]
    tuning_rows.append({
        "iteration": item["label"],
        "Lp_mm": item["variables"]["Lp"],
        "D_inset_mm": item["variables"]["D_inset"],
        "S11_at_9p4GHz_dB": f"{ov['S11_at_9p4_dB']:.5f}",
        "worst_S11_9p3_9p5GHz_dB": f"{ov['worst_in_9p3_9p5_dB']:.5f}",
        "minimum_S11_overview_dB": f"{ov['min_S11_dB']:.5f}",
        "minimum_frequency_overview_GHz": f"{ov['min_S11_frequency_GHz']:.4f}",
        "minimum_S11_fine_band_dB": f"{fi['min_S11_dB']:.5f}",
        "minimum_frequency_fine_band_GHz": f"{fi['minimum_frequency_GHz'] if 'minimum_frequency_GHz' in fi else fi['min_S11_frequency_GHz']:.4f}",
        "Zin_at_9p4GHz_ohm": f"{fi['Zin_at_9p4_ohm'][0]:.4f} {'+' if fi['Zin_at_9p4_ohm'][1] >= 0 else '-'} j{abs(fi['Zin_at_9p4_ohm'][1]):.4f}",
    })
write_dict_csv(RESULTS / "tuning_history.csv", tuning_rows)

summary = {
    "design": "A0_Patch_NoRadome",
    "final_variables": archive["variables"],
    "s11": s11_summary,
    "antenna_parameters_9p4GHz": {"raw": antenna["values"], "converted": antenna["converted"]},
    "port_mode": port,
    "convergence": {"status": convergence["status"], "num_adaptive_passes": convergence["num_adaptive_passes"], "final_delta_s": convergence["adaptive_passes"][-1].get("delta_s_max"), "sweeps": convergence["frequency_sweeps"]},
    "realized_gain_pattern_summary_dBi": {
        cut_name: {name: {"max_dBi": cut["series"][name]["max"], "at_theta_deg": cut["series"][name]["argmax_theta_deg"]} for name in ("RealizedGainTotal", "RealizedGainTheta", "RealizedGainPhi")}
        for cut_name, cut in far["cuts"].items()
    },
}
(RESULTS / "stage1_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"s11": s11_summary, "gain": antenna["converted"]}, ensure_ascii=False, indent=2))
