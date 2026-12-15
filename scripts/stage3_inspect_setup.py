"""MCP run_python_code: inspect adaptive status and solver-related setup properties."""
import json

s = hfss.setups[0]
keys = ("Frequency", "MaxDeltaS", "MaximumPasses", "MinimumConvergedPasses", "PercentRefinement", "BasisOrder", "UseIterativeSolver", "DrivenSolverType", "EnhancedLowFreqAccuracy")
out = {"setup": s.name, "is_solved": s.is_solved, "sweeps": {sw.name: sw.is_solved for sw in s.sweeps}, "props": {k: s.props.get(k, "<absent>") for k in keys}, "solver_like": {k: str(v) for k, v in s.props.items() if any(t in k.lower() for t in ("solver", "iterat", "precision", "direct", "domain", "lambda", "accuracy"))}}
result = json.dumps(out, ensure_ascii=False, indent=2, default=str)
