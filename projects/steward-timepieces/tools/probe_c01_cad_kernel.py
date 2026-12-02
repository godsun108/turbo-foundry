"""Report optional CAD-kernel availability on the Foundry runner.

This is an environment inventory only. It does not install dependencies or
make an unverified CAD kernel a mandatory CI dependency.
"""
import importlib
import json
import shutil
import sys


def main():
    executables = {
        name: shutil.which(name)
        for name in ("FreeCAD", "freecad", "freecadcmd", "FreeCADCmd")
    }
    modules = {}
    for name in ("OCP", "OCC", "FreeCAD", "Part"):
        try:
            module = importlib.import_module(name)
            modules[name] = {
                "available": True,
                "version": getattr(module, "__version__", None),
                "file": getattr(module, "__file__", None),
            }
        except Exception as exc:
            modules[name] = {"available": False, "reason": type(exc).__name__}
    print(json.dumps({
        "python": sys.version,
        "executables": executables,
        "modules": modules,
        "disposition": "INVENTORY_ONLY_NO_INSTALL_NO_RELEASE_CLAIM",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
