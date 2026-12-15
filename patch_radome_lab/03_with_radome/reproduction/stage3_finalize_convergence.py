from pathlib import Path
import json

r = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\03_with_radome\results")
d = json.loads((r / "convergence_adaptive.json").read_text(encoding="utf-8"))
completed = []
for p in d["adaptive_passes"]:
    if "delta_s_max" in p or p["step"] == "Adaptive Pass 1":
        q = dict(p)
        q["step"] = q["step"].replace("Adaptive Pass 11_2", "Adaptive Pass 11 (iterative continuation)")
        completed.append(q)
out = {
    "final_status": "Normal Completion",
    "completed_adaptive_passes": max(int(p["step"].split()[2].split("_")[0]) for p in completed if p["step"].startswith("Adaptive Pass")),
    "solver_recovery": {
        "initial": "Direct Solver completed passes 1-10; hf3d process exited at pass 11 (0xC0000409).",
        "resumed": "Same saved adaptive mesh; DrivenSolverType switched to Iterative Solver; native profile reports DCS-L2, 8 cores.",
        "convergence_criteria_changed": False,
    },
    "criteria": {"MaxDeltaS": 0.005, "MinimumConvergedPasses": 2, "MaximumPasses": 30},
    "passes": completed,
    "frequency_sweeps": d["frequency_sweeps"],
    "note": "The raw AEDT/PyAEDT profile combines the failed direct attempt and successful iterative continuation. This file lists completed passes only; convergence_adaptive.json remains the untouched raw parse.",
}
(r / "convergence_final.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
rows = ["adaptive_step,frequency_GHz,max_mag_delta_S"]
for p in completed:
    rows.append(f"{p['step']},{p.get('freq', '')},{p.get('delta_s_max', '')}")
(r / "convergence_adaptive_passes.csv").write_text("\n".join(rows) + "\n", encoding="utf-8-sig")
print(json.dumps(out, ensure_ascii=False, indent=2))
