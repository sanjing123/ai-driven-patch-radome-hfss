"""MCP run_python_code snippet: microstrip wave port at x=-Lg/2."""
import json

port_sheet = hfss.modeler.create_rectangle(
    orientation="YZ",
    origin=["-Lg/2", "-12.25mm", "0mm"],
    sizes=["24.5mm", "8mm"],
    name="PortSheet_Feed",
    material="vacuum",
    is_covered=True,
)

port = hfss.wave_port(
    assignment=port_sheet.name,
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

result = json.dumps({
    "sheet": {
        "name": port_sheet.name,
        "type": port_sheet.object_type,
        "bbox_mm": port_sheet.bounding_box,
        "area_mm2": port_sheet.faces[0].area,
    },
    "port": {
        "name": port.name,
        "type": port.type,
        "props": {k: str(v) for k, v in dict(port.props).items()},
    },
}, ensure_ascii=False, indent=2)
