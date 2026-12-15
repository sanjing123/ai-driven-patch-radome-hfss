import inspect
import json
from ansys.aedt.core import Hfss

info = {
    "desktop_type": type(desktop).__name__,
    "desktop_version": getattr(desktop, "aedt_version_id", None),
    "project_list": list(getattr(desktop, "project_list", [])),
    "active_project_attr": str(getattr(desktop, "active_project", None)),
    "hfss_signature": str(inspect.signature(Hfss)),
}
result = json.dumps(info, ensure_ascii=False, indent=2)
