"""Build Stage 3 comparison tables, metrics, and publication-ready figures from native AEDT exports."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(r"D:\AEDT_project\tianxian\patch_radome_lab")
A0 = ROOT / "01_patch_baseline" / "results"
A1 = ROOT / "03_with_radome" / "results"
FIG_A0 = ROOT / "01_patch_baseline" / "figures"
FIG_A1 = ROOT / "03_with_radome" / "figures"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def scalar(value):
    if isinstance(value, (list, tuple)):
        return float(value[0])
    return float(value)


def csv_write(path, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as h:
        w = csv.DictWriter(h, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


a0 = load(A0 / "iterations" / "02_length_Lp10p33.json")
a1 = load(A1 / "iterations" / "A1_Patch_WithDome_final.json")

# ---- S11 tables and metrics -------------------------------------------------
s11_rows = []
overview_summary = {}
for state, obj, prefix in (("A0", a0, "A0"), ("A1", a1, "A1")):
    sw = obj["sweeps"]["Sweep_9p1_9p7_Overview"]
    f = np.asarray(sw["frequency_GHz"], float); s = np.asarray(sw["S11_dB"], float)
    rr = np.asarray(sw["Zin_real_ohm"], float); rx = np.asarray(sw["Zin_imag_ohm"], float)
    band = (f >= 9.3 - 1e-10) & (f <= 9.5 + 1e-10)
    imin = int(np.argmin(s)); iw = int(np.where(band)[0][np.argmax(s[band])])
    crossings = []
    for i in range(len(f) - 1):
        if (s[i] + 10) * (s[i + 1] + 10) < 0:
            crossings.append(float(f[i] + (-10 - s[i]) * (f[i + 1] - f[i]) / (s[i + 1] - s[i])))
    overview_summary[state] = {
        "minimum_S11_dB": float(s[imin]), "minimum_frequency_GHz": float(f[imin]),
        "worst_S11_9p3_9p5_dB": float(s[iw]), "worst_frequency_GHz": float(f[iw]),
        "S11_at_9p4_dB": float(np.interp(9.4, f, s)),
        "Zin_at_9p4_real_ohm": float(np.interp(9.4, f, rr)), "Zin_at_9p4_imag_ohm": float(np.interp(9.4, f, rx)),
        "minus10dB_crossings_GHz": crossings,
        "minus10dB_bandwidth_MHz": (crossings[-1] - crossings[0]) * 1000 if len(crossings) >= 2 else None,
    }

bov, d_ov = a0["sweeps"]["Sweep_9p1_9p7_Overview"], a1["sweeps"]["Sweep_9p1_9p7_Overview"]
bf, d_fi = a0["sweeps"]["Sweep_9p3_9p5_Fine"], a1["sweeps"]["Sweep_9p3_9p5_Fine"]
for i in range(len(bov["frequency_GHz"])):
    bz = complex(bov["Zin_real_ohm"][i], bov["Zin_imag_ohm"][i]); dz = complex(d_ov["Zin_real_ohm"][i], d_ov["Zin_imag_ohm"][i])
    s11_rows.append({
        "frequency_GHz": f"{bov['frequency_GHz'][i]:.6f}",
        "A0_S11_dB": f"{bov['S11_dB'][i]:.8f}", "A1_S11_dB": f"{d_ov['S11_dB'][i]:.8f}", "A1_minus_A0_S11_dB": f"{d_ov['S11_dB'][i] - bov['S11_dB'][i]:.8f}",
        "A0_Zin_real_ohm": f"{bz.real:.8f}", "A0_Zin_imag_ohm": f"{bz.imag:.8f}", "A1_Zin_real_ohm": f"{dz.real:.8f}", "A1_Zin_imag_ohm": f"{dz.imag:.8f}",
        "A0_VSWR50": f"{(1 + abs((bz - 50) / (bz + 50))) / (1 - abs((bz - 50) / (bz + 50))):.8f}",
        "A1_VSWR50": f"{(1 + abs((dz - 50) / (dz + 50))) / (1 - abs((dz - 50) / (dz + 50))):.8f}",
    })
csv_write(A1 / "S11_A0_vs_A1_9p1_9p7.csv", s11_rows)

for state, sw, fn in (("A0", bf, "S11_A0_fine_9p3_9p5.csv"), ("A1", d_fi, "S11_A1_fine_9p3_9p5.csv")):
    rows = [{"frequency_GHz": f"{f:.6f}", "S11_dB": f"{s:.8f}", "Zin_real_ohm": f"{rr:.8f}", "Zin_imag_ohm": f"{rx:.8f}"} for f, s, rr, rx in zip(sw["frequency_GHz"], sw["S11_dB"], sw["Zin_real_ohm"], sw["Zin_imag_ohm"])]
    csv_write(A1 / fn, rows)

fine_a0_min = min(zip(bf["S11_dB"], bf["frequency_GHz"]))
fine_a1_min = min(zip(d_fi["S11_dB"], d_fi["frequency_GHz"]))
g0 = 10 ** (overview_summary["A0"]["S11_at_9p4_dB"] / 20)
g1 = 10 ** (overview_summary["A1"]["S11_at_9p4_dB"] / 20)
vswr0, vswr1 = (1 + g0) / (1 - g0), (1 + g1) / (1 - g1)

# ---- Antenna parameter table -----------------------------------------------
ap0, ap1 = load(A0 / "antenna_parameters_9p4GHz.json"), load(A1 / "antenna_parameters_9p4GHz.json")
r0, r1, c0, c1 = ap0["values"], ap1["values"], ap0["converted"], ap1["converted"]
param_rows = []
for label, key, conv, unit in (
    ("Peak directivity", "PeakDirectivity", "PeakDirectivity_dBi", "dBi"),
    ("Peak IEEE gain (excludes mismatch)", "PeakGain", "PeakGain_dBi", "dBi"),
    ("Peak realized gain (includes mismatch)", "PeakRealizedGain", "PeakRealizedGain_dBi", "dBi"),
    ("Radiation efficiency", "RadiationEfficiency", "RadiationEfficiency_percent", "%"),
    ("Total efficiency", "TotalEfficiency", "TotalEfficiency_percent", "%"),
):
    param_rows.append({"metric": label, "unit": unit, "A0_value": f"{c0[conv]:.6f}", "A1_value": f"{c1[conv]:.6f}", "A1_minus_A0": f"{c1[conv] - c0[conv]:+.6f}"})
for label, key, unit in (("Accepted power per 1 W incident", "AcceptedPower", "W/W_incident"), ("Radiated power per 1 W incident", "RadiatedPower", "W/W_incident")):
    param_rows.append({"metric": label, "unit": unit, "A0_value": f"{scalar(r0[key]):.9f}", "A1_value": f"{scalar(r1[key]):.9f}", "A1_minus_A0": f"{scalar(r1[key]) - scalar(r0[key]):+.9f}"})
csv_write(A1 / "antenna_parameters_A0_vs_A1.csv", param_rows)

# ---- Full-plane directional metrics ---------------------------------------
def plane_metrics(plane):
    curve = plane["curve"]
    angle = np.asarray([r["planar_angle_deg"] for r in curve], float)
    gain = np.asarray([r["realized_gain_total_dBi"] for r in curve], float)
    imax = int(np.argmax(gain)); peak = float(gain[imax]); peak_angle = float(angle[imax])
    threshold = peak - 10 * math.log10(2)
    dense = np.arange(peak_angle - 180.0, peak_angle + 180.0001, 0.01)
    vals = np.interp(dense % 360.0, angle, gain)
    center = int(np.argmin(np.abs(dense - peak_angle)))
    above = vals >= threshold
    left = center
    right = center
    while left > 0 and above[left - 1]:
        left -= 1
    while right < len(dense) - 1 and above[right + 1]:
        right += 1
    sidelobes = []
    for i in range(len(angle)):
        if gain[i] >= gain[(i - 1) % len(gain)] and gain[i] > gain[(i + 1) % len(gain)]:
            offset = ((angle[i] - peak_angle + 180.0) % 360.0) - 180.0
            if dense[left] - peak_angle + 0.02 <= offset <= dense[right] - peak_angle + 0.02:
                continue
            # A single back-lobe shoulder sampled on either side of 180 deg is reported through the maximum secondary lobe.
            sidelobes.append((float(angle[i]), float(gain[i]), float(gain[i] - peak)))
    sidelobes.sort(key=lambda t: -t[1])
    minima = []
    for i in range(len(angle)):
        if gain[i] <= gain[(i - 1) % len(gain)] and gain[i] < gain[(i + 1) % len(gain)]:
            minima.append((float(angle[i]), float(gain[i])))
    minima.sort(key=lambda t: t[1])
    return {
        "peak_direction_alpha_deg": peak_angle, "peak_realized_gain_dBi": peak,
        "half_power_threshold_dBi": float(threshold), "hpbw_deg": float(dense[right] - dense[left]),
        "half_power_boundaries_unwrapped_deg": [float(dense[left]), float(dense[right])],
        "broadside_realized_gain_dBi": float(np.interp(0.0, angle, gain)), "back_realized_gain_dBi": float(np.interp(180.0, angle, gain)),
        "strongest_sidelobe": {"alpha_deg": sidelobes[0][0], "gain_dBi": sidelobes[0][1], "relative_to_peak_dB": sidelobes[0][2]} if sidelobes else None,
        "second_sidelobe": {"alpha_deg": sidelobes[1][0], "gain_dBi": sidelobes[1][1], "relative_to_peak_dB": sidelobes[1][2]} if len(sidelobes) > 1 else None,
        "deepest_null": {"alpha_deg": minima[0][0], "gain_dBi": minima[0][1]},
    }

f0, f1 = load(A0 / "farfield_EH_full360_polar_9p4GHz.json"), load(A1 / "farfield_EH_full360_polar_9p4GHz.json")
patterns0, patterns1 = load(A0 / "farfield_EH_patterns_9p4GHz.json")["cuts"], load(A1 / "farfield_EH_patterns_9p4GHz.json")["cuts"]
plane0 = {k: plane_metrics(v) for k, v in f0["planes"].items()}
plane1 = {k: plane_metrics(v) for k, v in f1["planes"].items()}

# Cross-pol metrics on the standard half-cuts already use dB(RealizedGain...) values.
def series_max(cut, name):
    s = cut["series"][name]
    return {"max_dBi": s["max"], "at_theta_deg": s["argmax_theta_deg"]}

cross0 = {
    "E_plane": {**series_max(patterns0["E_plane_phi0"], "RealizedGainPhi"), "broadside_dBi": float(np.asarray(patterns0["E_plane_phi0"]["series"]["RealizedGainPhi"]["value"])[0])},
    "H_plane": {**series_max(patterns0["H_plane_phi90"], "RealizedGainTheta"), "broadside_dBi": float(np.asarray(patterns0["H_plane_phi90"]["series"]["RealizedGainTheta"]["value"])[0])},
}
cross1 = {
    "E_plane": {**series_max(patterns1["E_plane_phi0"], "RealizedGainPhi"), "broadside_dBi": float(np.asarray(patterns1["E_plane_phi0"]["series"]["RealizedGainPhi"]["value"])[0])},
    "H_plane": {**series_max(patterns1["H_plane_phi90"], "RealizedGainTheta"), "broadside_dBi": float(np.asarray(patterns1["H_plane_phi90"]["series"]["RealizedGainTheta"]["value"])[0])},
}

# Write full-360 comparison CSV in the same angle convention as the polar data.
rows = []
for name in ("E_plane_xz", "H_plane_yz"):
    c0cmp = {round(r["planar_angle_deg"], 6): r for r in f0["planes"][name]["curve"]}
    c1cmp = {round(r["planar_angle_deg"], 6): r for r in f1["planes"][name]["curve"]}
    for angle in sorted(c0cmp):
        z0, z1 = c0cmp[angle], c1cmp[angle]
        rows.append({
            "plane": name, "planar_alpha_deg": f"{angle:.1f}",
            "A0_total_realized_dBi": f"{z0['realized_gain_total_dBi']:.8f}", "A1_total_realized_dBi": f"{z1['realized_gain_total_dBi']:.8f}", "A1_minus_A0_total_dB": f"{z1['realized_gain_total_dBi'] - z0['realized_gain_total_dBi']:+.8f}",
            "A0_co_pol_realized_dBi": f"{z0['realized_gain_co_pol_dBi']:.8f}", "A1_co_pol_realized_dBi": f"{z1['realized_gain_co_pol_dBi']:.8f}",
            "A0_cross_pol_realized_dBi": f"{z0['realized_gain_cross_pol_dBi']:.8f}", "A1_cross_pol_realized_dBi": f"{z1['realized_gain_cross_pol_dBi']:.8f}",
        })
csv_write(A1 / "patterns_A0_vs_A1_full360_9p4GHz.csv", rows)

d_direct = c1["PeakDirectivity_dBi"] - c0["PeakDirectivity_dBi"]
d_ieee = c1["PeakGain_dBi"] - c0["PeakGain_dBi"]
d_real = c1["PeakRealizedGain_dBi"] - c0["PeakRealizedGain_dBi"]
d_radeff = c1["RadiationEfficiency_percent"] - c0["RadiationEfficiency_percent"]
d_toteff = c1["TotalEfficiency_percent"] - c0["TotalEfficiency_percent"]

metrics = {
    "states": {"A0": "Patch_Radome_Stage1 / A0_Patch_NoRadome", "A1": "Patch_Radome_WithDome / A1_Patch_WithDome"},
    "frequency_GHz": 9.4,
    "s11": {"A0_overview": overview_summary["A0"], "A1_overview": overview_summary["A1"], "A0_fine_min": {"S11_dB": fine_a0_min[0], "frequency_GHz": fine_a0_min[1]}, "A1_fine_min": {"S11_dB": fine_a1_min[0], "frequency_GHz": fine_a1_min[1]}, "resonance_shift_MHz_A1_minus_A0": (fine_a1_min[1] - fine_a0_min[1]) * 1000, "minimum_depth_change_dB_A1_minus_A0": fine_a1_min[0] - fine_a0_min[0], "delta_S11_at_9p4_dB_A1_minus_A0": overview_summary["A1"]["S11_at_9p4_dB"] - overview_summary["A0"]["S11_at_9p4_dB"], "VSWR50_at_9p4": {"A0": vswr0, "A1": vswr1}},
    "antenna_parameters_9p4": {"A0_raw": r0, "A1_raw": r1, "A0_converted": c0, "A1_converted": c1, "changes_A1_minus_A0": {"PeakDirectivity_dB": d_direct, "PeakGain_dB": d_ieee, "PeakRealizedGain_dB": d_real, "RadiationEfficiency_percentage_points": d_radeff, "TotalEfficiency_percentage_points": d_toteff}},
    "patterns": {"A0": plane0, "A1": plane1, "cross_pol_half_cut": {"A0": cross0, "A1": cross1}},
    "convergence": {
        "A0": "15 completed adaptive passes on final strict setup; Delta S pass 14 = 0.00482, pass 15 = 0.00471; both sweeps converged",
        "A1": "Direct solver completed passes 1-10 then hf3d exited at pass 11. Resumed same saved mesh with iterative DCS-L2, 8 cores; completed pass 11 = 0.00634, pass 12 = 0.002991, pass 13 = 0.002127; Normal Completion; both sweeps converged",
    },
}
(A1 / "comparison_metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")

# ---- Figures ---------------------------------------------------------------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.titleweight": "bold"})
blue, orange, ink = "#1565a8", "#d95f02", "#263238"

# S11 overlay.
fig, ax = plt.subplots(figsize=(9.4, 5.4), constrained_layout=True)
ax.axvspan(9.3, 9.5, color="#e3f3e7", alpha=0.9, label="Required band 9.3–9.5 GHz")
ax.plot(bov["frequency_GHz"], bov["S11_dB"], color=blue, lw=2.4, label="A0: no radome")
ax.plot(d_ov["frequency_GHz"], d_ov["S11_dB"], color=orange, lw=2.4, label="A1: with radome")
ax.axhline(-10, color="#b3261e", ls=":", lw=1.4, label="−10 dB match threshold")
ax.scatter([fine_a0_min[1]], [fine_a0_min[0]], s=42, color=blue, edgecolor="white", zorder=6)
ax.scatter([fine_a1_min[1]], [fine_a1_min[0]], s=42, color=orange, edgecolor="white", zorder=6)
ax.annotate(f"A0 min {fine_a0_min[0]:.2f} dB\n@ {fine_a0_min[1]:.4f} GHz", xy=(fine_a0_min[1], fine_a0_min[0]), xytext=(9.47, -23.7), fontsize=9.1, color="#0d4b80", arrowprops={"arrowstyle":"->","color":blue,"lw":1.0})
ax.annotate(f"A1 min {fine_a1_min[0]:.2f} dB\n@ {fine_a1_min[1]:.4f} GHz", xy=(fine_a1_min[1], fine_a1_min[0]), xytext=(9.515, -8.1), fontsize=9.1, color="#8a3d05", arrowprops={"arrowstyle":"->","color":orange,"lw":1.0})
ax.scatter([9.4,9.4], [overview_summary["A0"]["S11_at_9p4_dB"], overview_summary["A1"]["S11_at_9p4_dB"]], marker="s", s=24, color=[blue,orange], zorder=6)
ax.set_xlim(9.1, 9.7); ax.set_ylim(-25.5, 0)
ax.set_xlabel("Frequency (GHz)"); ax.set_ylabel(r"$S_{11}$ (dB)")
ax.set_title("A0 vs A1 — Free-Space Input Reflection (9.4 GHz Adaptive Mesh)")
ax.grid(True, alpha=0.28); ax.legend(loc="lower left", fontsize=8.8, framealpha=0.95)
fig.savefig(FIG_A1 / "S11_A0_vs_A1_9p1_9p7GHz.png", dpi=220)
plt.close(fig)

# Gain and efficiency bars.
fig, (axg, axe) = plt.subplots(1, 2, figsize=(12.0, 5.4))
fig.subplots_adjust(left=0.075, right=0.98, bottom=0.205, top=0.83, wspace=0.21)
labels_g = ["Directivity", "IEEE gain\n(excl. mismatch)", "Realized gain\n(incl. mismatch)"]
v0g = [c0["PeakDirectivity_dBi"], c0["PeakGain_dBi"], c0["PeakRealizedGain_dBi"]]
v1g = [c1["PeakDirectivity_dBi"], c1["PeakGain_dBi"], c1["PeakRealizedGain_dBi"]]
xg = np.arange(3); bw=0.35
axg.bar(xg-bw/2, v0g, bw, color=blue, label="A0: no radome")
axg.bar(xg+bw/2, v1g, bw, color=orange, label="A1: with radome")
for x, a, b in zip(xg, v0g, v1g):
    axg.text(x-bw/2, a+0.06, f"{a:.3f}", ha="center", va="bottom", fontsize=8.5)
    axg.text(x+bw/2, b+0.06, f"{b:.3f}", ha="center", va="bottom", fontsize=8.5)
axg.set_xticks(xg); axg.set_xticklabels(labels_g, fontsize=9.3); axg.set_ylim(0, 8.4); axg.set_ylabel("Peak value at 9.4 GHz (dBi)")
axg.set_title("Gain and directivity", pad=14); axg.grid(axis="y", alpha=0.25)
labels_e = ["Radiation efficiency\n(Prad / Paccepted)", "Total efficiency\n(Prad / Pincident)"]
v0e = [c0["RadiationEfficiency_percent"], c0["TotalEfficiency_percent"]]
v1e = [c1["RadiationEfficiency_percent"], c1["TotalEfficiency_percent"]]
xe=np.arange(2)
axe.bar(xe-bw/2, v0e, bw, color=blue, label="A0: no radome")
axe.bar(xe+bw/2, v1e, bw, color=orange, label="A1: with radome")
for x, a, b in zip(xe, v0e, v1e):
    axe.text(x-bw/2, a+0.7, f"{a:.2f}%", ha="center", va="bottom", fontsize=8.5)
    axe.text(x+bw/2, b+0.7, f"{b:.2f}%", ha="center", va="bottom", fontsize=8.5)
axe.set_xticks(xe); axe.set_xticklabels(labels_e, fontsize=9.3); axe.set_ylim(0, 112); axe.set_ylabel("Efficiency (%)")
axe.set_title("Efficiency at 9.4 GHz", pad=14); axe.grid(axis="y", alpha=0.25)
handles = [plt.Rectangle((0,0),1,1,color=blue), plt.Rectangle((0,0),1,1,color=orange)]
fig.legend(handles, ["A0: no radome", "A1: with radome"], loc="lower center", ncol=2, frameon=True, bbox_to_anchor=(0.5,0.025), fontsize=9.2)
fig.suptitle("A0 vs A1 — Gain and Efficiency at 9.4 GHz", fontsize=13.5, fontweight="bold", y=0.975)
fig.savefig(FIG_A1 / "gain_efficiency_A0_vs_A1_9p4GHz.png", dpi=220, facecolor="white")
plt.close(fig)

# E/H rectangular realized-gain overlays on standard half-cuts.
fig, axes = plt.subplots(1, 2, figsize=(12.2, 5.0), constrained_layout=True, sharey=True)
for ax, p0, p1, title in zip(axes, ("E_plane_phi0", "H_plane_phi90"), ("E_plane_phi0", "H_plane_phi90"), ("E-plane cut: φ = 0° (x–z plane)", "H-plane cut: φ = 90° (y–z plane)")):
    s0, s1 = patterns0[p0]["series"], patterns1[p1]["series"]
    th = np.asarray(s0["RealizedGainTotal"]["theta_deg"], float)
    g0a, g1a = np.asarray(s0["RealizedGainTotal"]["value"], float), np.asarray(s1["RealizedGainTotal"]["value"], float)
    ax.plot(th, g0a, color=blue, lw=2.3, label="A0: no radome")
    ax.plot(th, g1a, color=orange, lw=2.3, label="A1: with radome")
    imax0, imax1 = int(np.argmax(g0a)), int(np.argmax(g1a))
    ax.scatter([th[imax0], th[imax1]], [g0a[imax0], g1a[imax1]], color=[blue, orange], s=30, zorder=5)
    ax.set_title(title); ax.set_xlabel("Polar angle θ (deg)"); ax.set_xlim(0, 180); ax.set_xticks(np.arange(0,181,30)); ax.set_ylim(-31, 10); ax.grid(True, alpha=0.28)
    ax.legend(loc="lower left", fontsize=8.7, framealpha=0.95)
axes[0].set_ylabel("Realized gain (dBi)")
fig.suptitle("A0 vs A1 — Total Realized-Gain E/H Cuts at 9.4 GHz", fontsize=13.5, fontweight="bold")
fig.savefig(FIG_A1 / "patterns_EH_A0_vs_A1_9p4GHz.png", dpi=220, facecolor="white")
plt.close(fig)

# Full-circle polar overlays, 0 deg = broadside +z, clockwise positive.
fig, axes = plt.subplots(1, 2, figsize=(12.0, 6.5), subplot_kw={"projection": "polar"})
fig.subplots_adjust(left=0.045, right=0.96, bottom=0.095, top=0.80, wspace=0.18)
for ax, name, title, direction_note in zip(axes, ("E_plane_xz", "H_plane_yz"), ("E-plane (x–z), φ = 0°/180°", "H-plane (y–z), φ = 90°/270°"), ("0° = +z broadside; clockwise toward +x", "0° = +z broadside; clockwise toward +y")):
    for src, color, label in ((f0, blue, "A0: no radome"), (f1, orange, "A1: with radome")):
        p = src["planes"][name]; rows_polar = p["curve"] + [p["closure_at_360"]]
        ang = np.deg2rad([r["planar_angle_deg"] for r in rows_polar]); gain = np.asarray([r["realized_gain_total_dBi"] for r in rows_polar], float)
        ax.plot(ang, gain + 30.0, color=color, lw=2.6, label=f"{label} (peak {gain.max():.2f} dBi)")
    ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_thetagrids(np.arange(0,360,30), labels=[f"{a}°" for a in range(0,360,30)])
    ax.set_rlim(0,40); ax.set_rticks([0,10,20,30,40]); ax.set_yticklabels(["−30","−20","−10","0","+10"]); ax.set_rlabel_position(338); ax.tick_params(axis="y", labelsize=8.3, pad=1); ax.grid(True, color="#9aa4ae", lw=0.75, alpha=0.55); ax.spines["polar"].set_color("#53606b")
    ax.set_title(f"{title}\n{direction_note}", pad=20, fontsize=12.1, fontweight="bold", linespacing=1.45)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5,-0.24), fontsize=8.5, framealpha=0.96)
fig.suptitle("A0 vs A1 — Full 360° Polar Realized-Gain Cuts at 9.4 GHz", fontsize=13.6, fontweight="bold", y=0.985)
fig.text(0.5, 0.012, "Radial scale: realized gain in dBi (linear in dB; includes port mismatch).", ha="center", fontsize=9.2, color="#4c5660")
fig.savefig(FIG_A1 / "polar_EH_A0_vs_A1_9p4GHz.png", dpi=230, bbox_inches="tight", facecolor="white")
plt.close(fig)

print(json.dumps({"s11_A0": overview_summary["A0"], "s11_A1": overview_summary["A1"], "fineMin": {"A0": fine_a0_min, "A1": fine_a1_min}, "resonance_shift_MHz": metrics["s11"]["resonance_shift_MHz_A1_minus_A0"], "VSWR9p4": [vswr0, vswr1], "antennaA0": c0, "antennaA1": c1, "changes": metrics["antenna_parameters_9p4"]["changes_A1_minus_A0"], "patterns": {"A0": plane0, "A1": plane1, "cross": {"A0": cross0, "A1": cross1}}}, ensure_ascii=False, indent=2))
