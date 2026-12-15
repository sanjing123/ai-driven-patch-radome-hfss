"""MCP run_python_code: assign the specified lossy dielectric to the dome only."""
import json

radome_mat_name = "Radome_Equivalent_Dk3p2_Df0p008"
if radome_mat_name not in hfss.materials.material_keys:
    radome_mat = hfss.materials.add_material(radome_mat_name)
    radome_mat.permeability = 1.0
    radome_mat.permittivity = 3.2
    radome_mat.conductivity = 0.0
    radome_mat.dielectric_loss_tangent = 0.008
    radome_mat.update()
else:
    radome_mat = hfss.materials[radome_mat_name]

assigned = hfss.assign_material("dome", radome_mat_name)
hfss.save_project()
mat_actual = hfss.materials[radome_mat_name]
obj_actual = hfss.modeler["dome"]
result = json.dumps({
    "material": radome_mat_name,
    "assigned": assigned,
    "object_material_readback": obj_actual.material_name,
    "properties": {
        "relative_permittivity": mat_actual.permittivity.value,
        "dielectric_loss_tangent": mat_actual.dielectric_loss_tangent.value,
        "relative_permeability": mat_actual.permeability.value,
        "conductivity_S_per_m": mat_actual.conductivity.value,
    },
}, ensure_ascii=False, indent=2)
