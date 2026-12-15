"""Clean reconstruction of A0_Patch_NoRadome through PyAEDT-MCP.

Run inside the PyAEDT-MCP `run_python_code` tool in a fresh AEDT 2023.1
session with no project open. The MCP tool supplies `aedt_port`. The script
creates and saves the final tuned geometry and solver configuration. Set
SOLVE=True to also run the blocking solve.
"""
from pathlib import Path

from ansys.aedt.core import Hfss

SOLVE = False
ROOT = Path(r"D:\AEDT_project\tianxian\patch_radome_lab\01_patch_baseline")
PROJECT = ROOT / "Patch_Radome_Stage1.aedt"
ROOT.mkdir(parents=True, exist_ok=True)

hfss = Hfss(
    project="Patch_Radome_Stage1",
    design="A0_Patch_NoRadome",
    solution_type="Modal",
    version="2023.1",
    port=aedt_port,
    non_graphical=False,
    new_desktop=False,
    close_on_exit=False,
)
hfss.modeler.model_units = "mm"
hfss.save_project(str(PROJECT), overwrite=True)

# Electromagnetic materials.
d_sub = "Rogers_RT_duroid_5880_Dk2p20_Df0p0009"
d_cu = "Copper_Annealed_58MSpm"
mat_sub = hfss.materials.add_material(d_sub)
mat_sub.permeability = 1.0
mat_sub.permittivity = 2.20
mat_sub.conductivity = 0.0
mat_sub.dielectric_loss_tangent = 0.0009
mat_sub.update()
mat_cu = hfss.materials.add_material(d_cu)
mat_cu.permeability = 1.0
mat_cu.conductivity = 58000000.0
mat_cu.dielectric_loss_tangent = 0.0
mat_cu.update()

# Final tuned design variables (all lengths have explicit units).
parameters = {
    "Lg": "40mm",          # ground-board size along feed (x)
    "Wg": "40mm",          # ground-board size transverse (y)
    "h_sub": "1.575mm",    # Rogers 5880 thickness
    "t_cu": "0.035mm",     # copper thickness
    "Lp": "10.33mm",       # final tuned resonant length along x
    "Wp": "12.6mm",        # patch width along y
    "wf": "4.9mm",         # nominal 50-ohm microstrip width
    "D_inset": "3.10mm",   # inset depth from leading patch edge
    "G_slot": "1.00mm",    # width of each inset-side air slot
}
for key, value in parameters.items():
    hfss[key] = value

# Laminate stack: ground z=-t_cu..0, substrate z=0..h_sub.
hfss.modeler.create_box(["-Lg/2", "-Wg/2", "0mm"], ["Lg", "Wg", "h_sub"],
                        name="Substrate_Rogers5880", material=d_sub,
                        color=(35, 160, 115), transparency=0.35)
hfss.modeler.create_box(["-Lg/2", "-Wg/2", "-t_cu"], ["Lg", "Wg", "t_cu"],
                        name="Ground_Copper", material=d_cu,
                        color=(184, 115, 51), transparency=0.0)

# Top copper: patch minus two inset slots, then union with microstrip feed.
patch = hfss.modeler.create_box(["-Lp/2", "-Wp/2", "h_sub"], ["Lp", "Wp", "t_cu"],
                                name="Patch_Radiating", material=d_cu,
                                color=(255, 140, 35), transparency=0.0)
slot_top = hfss.modeler.create_box(["-Lp/2-0.2mm", "wf/2", "h_sub-0.1mm"],
                                   ["D_inset+0.2mm", "G_slot", "t_cu+0.2mm"],
                                   name="Tool_InsetSlot_Top", material="vacuum")
slot_bottom = hfss.modeler.create_box(["-Lp/2-0.2mm", "-wf/2-G_slot", "h_sub-0.1mm"],
                                      ["D_inset+0.2mm", "G_slot", "t_cu+0.2mm"],
                                      name="Tool_InsetSlot_Bottom", material="vacuum")
patch.subtract([slot_top, slot_bottom], keep_originals=False)
feed = hfss.modeler.create_box(["-Lg/2", "-wf/2", "h_sub"],
                               ["Lg/2-Lp/2+D_inset", "wf", "t_cu"],
                               name="Feed_Microstrip", material=d_cu,
                               color=(255, 140, 35), transparency=0.0)
patch.unite([feed])

# Native open region with radiation boundary. Adding the port/backing next
# automatically expands it to maintain clearance around those objects.
hfss.create_open_region(frequency="9.4GHz", boundary="Radiation", apply_infinite_ground=False)

# Modal wave port on the microstrip launch cross-section x=-20 mm.
port_sheet = hfss.modeler.create_rectangle(
    orientation="YZ", origin=["-Lg/2", "-12.25mm", "0mm"], sizes=["24.5mm", "8mm"],
    name="PortSheet_Feed", material="vacuum", is_covered=True,
)
port = hfss.wave_port(
    assignment=port_sheet.name, create_port_sheet=False, create_pec_cap=False,
    integration_line=[["-20mm", "0mm", "0mm"], ["-20mm", "0mm", "1.575mm"]],
    port_on_plane=True, modes=1, impedance=50.0, name="WavePort_Feed_50ohm",
    renormalize=True, deembed=0.0, is_microstrip=False, characteristic_impedance="Zpi",
)
# The open region surrounds the port, so this explicit exterior PEC backing
# tells HFSS which side is inside the computational domain. It is a port
# termination only and has no overlap with the antenna or substrate.
hfss.modeler.create_box(["-21.4mm", "-12.25mm", "0mm"], ["1.4mm", "24.5mm", "8mm"],
                        name="PEC_PortBacking", material="pec",
                        color=(120, 120, 120), transparency=0.72)

# Final, deliberately strict adaptive setup.
setup = hfss.create_setup(
    name="Setup_Adaptive_9p4GHz", setup_type="HFSSDriven", Frequency="9.4GHz",
    MaximumPasses=30, MaxDeltaS=0.005, MinimumConvergedPasses=2, PercentRefinement=30,
)
hfss.create_linear_count_sweep(setup=setup.name, unit="GHz", start_frequency=9.1,
    stop_frequency=9.7, num_of_freq_points=121, name="Sweep_9p1_9p7_Overview",
    save_fields=False, save_rad_fields=False, sweep_type="Interpolating",
    interpolation_tol=0.1, interpolation_max_solutions=250)
hfss.create_linear_count_sweep(setup=setup.name, unit="GHz", start_frequency=9.3,
    stop_frequency=9.5, num_of_freq_points=81, name="Sweep_9p3_9p5_Fine",
    save_fields=False, save_rad_fields=False, sweep_type="Interpolating",
    interpolation_tol=0.05, interpolation_max_solutions=250)
hfss.save_project()

if SOLVE:
    hfss.analyze_setup(setup.name)

print(f"Saved {PROJECT} / {hfss.design_name}")
