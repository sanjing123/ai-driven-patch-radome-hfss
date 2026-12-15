"""MCP run_python_code: use HFSS iterative solver for the large A1 matrix without changing convergence criteria."""
import json

setup_solver = hfss.setups[0]
old_solver = setup_solver.props.get("DrivenSolverType", None)
setup_solver.auto_update = False
setup_solver.props["DrivenSolverType"] = "Iterative Solver"
setup_solver.auto_update = True
updated = setup_solver.update()
hfss.save_project()
result = json.dumps({"old_solver": old_solver, "new_solver": setup_solver.props.get("DrivenSolverType"), "updated": updated, "MaxDeltaS": setup_solver.props["MaxDeltaS"], "MaximumPasses": setup_solver.props["MaximumPasses"], "is_solved_after_edit": setup_solver.is_solved}, ensure_ascii=False, indent=2)
