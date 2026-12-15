"""MCP run_python_code snippet: define the two electromagnetic materials."""
import json

substrate_material = "Rogers_RT_duroid_5880_Dk2p20_Df0p0009"
copper_material = "Copper_Annealed_58MSpm"

if substrate_material not in hfss.materials.material_keys:
    substrate = hfss.materials.add_material(substrate_material)
    substrate.permeability = 1.0
    substrate.permittivity = 2.20
    substrate.conductivity = 0.0
    substrate.dielectric_loss_tangent = 0.0009
    substrate.update()
else:
    substrate = hfss.materials[substrate_material]

if copper_material not in hfss.materials.material_keys:
    copper = hfss.materials.add_material(copper_material)
    copper.permeability = 1.0
    copper.conductivity = 58000000.0
    copper.dielectric_loss_tangent = 0.0
    copper.update()
else:
    copper = hfss.materials[copper_material]

hfss.save_project()
result = json.dumps({
    "substrate": {
        "name": substrate.name,
        "relative_permittivity": substrate.permittivity.value,
        "relative_permeability": substrate.permeability.value,
        "conductivity_S_per_m": substrate.conductivity.value,
        "dielectric_loss_tangent": substrate.dielectric_loss_tangent.value,
    },
    "copper": {
        "name": copper.name,
        "relative_permeability": copper.permeability.value,
        "conductivity_S_per_m": copper.conductivity.value,
        "dielectric_loss_tangent": copper.dielectric_loss_tangent.value,
    },
}, ensure_ascii=False, indent=2)
