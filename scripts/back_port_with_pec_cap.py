"""MCP run_python_code snippet: replace the internal port with a PEC-backed wave port."""
import json

old_port = next(b for b in hfss.boundaries if b.name == "WavePort_Feed_50ohm")
old_port.delete()

port = hfss.wave_port(
    assignment="PortSheet_Feed",
    create_port_sheet=False,
    create_pec_cap=True,
    integration_line=[["-20mm", "0mm", "0mm"], ["-20mm", "0mm", "1.575mm"]],
    port_on_plane=True,
    modes=1,
    impedance=50.0,
    name="WavePort_Feed_50ohm",
    renormalize=True,
    deembed=0.0,
    is_microstrip=False,
    characteristic_impedance="Zpi",
)
hfss.save_project()

objs = {}
for name in list(hfss.modeler.object_names):
    obj = hfss.modeler[name]
    objs[name] = {"type": obj.object_type, "material": obj.material_name, "bbox_mm": obj.bounding_box}

result = json.dumps({
    "objects": objs,
    "boundaries": [{"name": b.name, "type": b.type} for b in hfss.boundaries],
}, ensure_ascii=False, indent=2)
