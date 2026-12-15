"""Render full-360-degree E/H polar cuts from the native HFSS far-field export."""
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
source = json.loads((RESULTS / "farfield_EH_full360_polar_9p4GHz.json").read_text(encoding="utf-8"))

planes = {}
for name, plane in source["planes"].items():
    rows = plane["curve"] + [plane["closure_at_360"]]
    planes[name] = {
        "angle_deg": np.asarray([r["planar_angle_deg"] for r in rows], float),
        "realized_total_dBi": np.asarray([r["realized_gain_total_dBi"] for r in rows], float),
        "realized_co_dBi": np.asarray([r["realized_gain_co_pol_dBi"] for r in rows], float),
        "realized_cross_dBi": np.asarray([r["realized_gain_cross_pol_dBi"] for r in rows], float),
        "gain_total_dBi": np.asarray([r["gain_total_dBi"] for r in rows], float),
        "gain_co_dBi": np.asarray([r["gain_co_pol_dBi"] for r in rows], float),
    }
    out_rows = []
    for i in range(len(rows)):
        out_rows.append({
            "planar_angle_deg": f"{planes[name]['angle_deg'][i]:.1f}",
            "realized_gain_total_dBi": f"{planes[name]['realized_total_dBi'][i]:.8f}",
            "realized_gain_co_pol_dBi": f"{planes[name]['realized_co_dBi'][i]:.8f}",
            "realized_gain_cross_pol_dBi": f"{planes[name]['realized_cross_dBi'][i]:.8f}",
            "gain_total_dBi": f"{planes[name]['gain_total_dBi'][i]:.8f}",
            "gain_co_pol_dBi": f"{planes[name]['gain_co_dBi'][i]:.8f}",
        })
    with (RESULTS / f"pattern_{name}_full360_9p4GHz.csv").open("w", newline="", encoding="utf-8-sig") as h:
        w = csv.DictWriter(h, fieldnames=list(out_rows[0])); w.writeheader(); w.writerows(out_rows)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.titleweight": "bold"})


def style_polar(ax, rmin, rmax, ticks, labels=None):
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_thetagrids(np.arange(0, 360, 30), labels=[f"{a}°" for a in range(0, 360, 30)])
    ax.set_rlim(0, rmax - rmin)
    ax.set_rticks([t - rmin for t in ticks])
    ax.set_yticklabels(labels if labels is not None else [f"{t:+d}" if t > 0 else f"{t:d}" for t in ticks])
    ax.set_rlabel_position(338)
    ax.tick_params(axis="y", labelsize=8.5, pad=1)
    ax.grid(True, color="#9aa4ae", linewidth=0.75, alpha=0.55)
    ax.spines["polar"].set_color("#53606b")
    ax.spines["polar"].set_linewidth(1.1)


# Figure 1: familiar single-curve polar plots of total realized gain in dBi.
fig, axes = plt.subplots(1, 2, figsize=(12.0, 6.5), subplot_kw={"projection": "polar"})
fig.subplots_adjust(left=0.045, right=0.96, bottom=0.095, top=0.80, wspace=0.18)
for ax, (name, title, direction_note, color) in zip(
    axes,
    [
        ("E_plane_xz", "E-plane (x–z), φ = 0°/180°", "0° = +z broadside; clockwise toward +x", "#1558a6"),
        ("H_plane_yz", "H-plane (y–z), φ = 90°/270°", "0° = +z broadside; clockwise toward +y", "#12756f"),
    ],
):
    p = planes[name]
    theta = np.deg2rad(p["angle_deg"])
    total = p["realized_total_dBi"]
    rmin, rmax = -30.0, 10.0
    ax.plot(theta, total - rmin, color=color, lw=2.8, solid_capstyle="round", label="Total realized gain")
    style_polar(ax, rmin, rmax, [-30, -20, -10, 0, 10])
    imax = int(np.argmax(total))
    ax.scatter(theta[imax], total[imax] - rmin, s=40, color="#d95f02", edgecolor="white", linewidth=0.8, zorder=6)
    ax.annotate(
        f"Peak {total[imax]:.2f} dBi\nat α = {p['angle_deg'][imax]:.0f}°",
        xy=(theta[imax], total[imax] - rmin),
        xytext=(42 if name == "E_plane_xz" else -72, 34),
        textcoords="offset points",
        fontsize=9.3,
        color="#6b3608",
        ha="left" if name == "E_plane_xz" else "right",
        va="center",
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "#fff8e8", "edgecolor": "#e5bc72", "alpha": 0.94},
        arrowprops={"arrowstyle": "->", "color": "#9b5b17", "lw": 1.05, "shrinkA": 2, "shrinkB": 4},
        zorder=8,
    )
    ax.set_title(f"{title}\n{direction_note}", pad=20, fontsize=12.1, fontweight="bold", linespacing=1.45)

fig.suptitle("A0_Patch_NoRadome — Full 360° Polar Cuts at 9.4 GHz", fontsize=13.6, fontweight="bold", y=0.985)
fig.text(0.5, 0.012, "Radial scale: total realized gain in dBi (linear in dB; includes port mismatch).", ha="center", fontsize=9.2, color="#4c5660")
fig.savefig(FIGURES / "polar_EH_total_realized_gain_9p4GHz.png", dpi=240, bbox_inches="tight", facecolor="white")
plt.close(fig)


# Figure 2: same polar cuts, decomposed into co- and cross-polarized realized gain.
fig, axes = plt.subplots(1, 2, figsize=(12.0, 7.0), subplot_kw={"projection": "polar"})
fig.subplots_adjust(left=0.045, right=0.96, bottom=0.24, top=0.81, wspace=0.18)
for ax, (name, title, direction_note, co_label, cross_label) in zip(
    axes,
    [
        ("E_plane_xz", "E-plane (x–z), φ = 0°/180°", "0° = +z broadside; clockwise toward +x", "Co-pol: θ component", "Cross-pol: φ component"),
        ("H_plane_yz", "H-plane (y–z), φ = 90°/270°", "0° = +z broadside; clockwise toward +y", "Co-pol: φ component", "Cross-pol: θ component"),
    ],
):
    p = planes[name]
    theta = np.deg2rad(p["angle_deg"])
    total, co, cross = p["realized_total_dBi"], p["realized_co_dBi"], p["realized_cross_dBi"]
    rmin, rmax = -60.0, 10.0
    ax.plot(theta, total - rmin, color="#222222", lw=1.35, ls="--", label="Total realized gain", zorder=2)
    ax.plot(theta, co - rmin, color="#1558a6", lw=2.4, label=co_label, zorder=4)
    ax.plot(theta, cross - rmin, color="#d95f02", lw=2.0, label=cross_label, zorder=5)
    style_polar(ax, rmin, rmax, [-60, -50, -40, -30, -20, -10, 0, 10])
    ax.set_title(f"{title}\n{direction_note}", pad=20, fontsize=12.1, fontweight="bold", linespacing=1.45)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.095), ncol=1, fontsize=8.6, frameon=True, framealpha=0.97)

fig.suptitle("A0_Patch_NoRadome — Co- and Cross-Polarized Realized Gain at 9.4 GHz", fontsize=13.6, fontweight="bold", y=0.985)
fig.text(0.5, 0.012, "Radial scale: dBi (linear in dB); cross-pol at −60 dBi is at the radial floor.", ha="center", fontsize=9.2, color="#4c5660")
fig.savefig(FIGURES / "polar_EH_co_cross_9p4GHz.png", dpi=240, bbox_inches="tight", facecolor="white")
plt.close(fig)

print(json.dumps({
    "total_polar": str(FIGURES / "polar_EH_total_realized_gain_9p4GHz.png"),
    "co_cross_polar": str(FIGURES / "polar_EH_co_cross_9p4GHz.png"),
    "points_per_full_cut": len(planes["E_plane_xz"]["angle_deg"]),
}, ensure_ascii=False, indent=2))
