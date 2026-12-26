"""Report which creative tools are available. Installs nothing and stays offline.

Usage: python3 scripts/check.py [project-folder]
Pass a project folder to include tools installed only inside that project.
"""
import importlib.util
import json
import shutil
import sys
from pathlib import Path

COMMANDS = {
    "ffmpeg": "Render QA, Sound Designer",
    "ffprobe": "Render QA (installs with ffmpeg)",
    "blender": "Cinematographer, Product Rendering",
    "swift": "Product Rendering, for Apple Object Capture on a Mac",
    "node": "Motion Designer and 3D Web Pipeline",
    "npx": "Motion Designer and 3D Web Pipeline (installs with node)",
    "hyperframes": "Motion Designer, if you choose HyperFrames",
    "remotion": "Motion Designer, if you choose Remotion",
    "gltf-transform": "3D Web Pipeline",
    "aerender": "Motion Designer, if you use After Effects",
}
MODULES = {name: "Reference Analysis, for shot detection"
           for name in ("scenedetect", "numpy", "cv2")}

if len(sys.argv) > 2 or (len(sys.argv) == 2 and not Path(sys.argv[1]).is_dir()):
    sys.exit("Usage: python3 scripts/check.py [project-folder]")
local = Path(sys.argv[1]) / "node_modules" / ".bin" if len(sys.argv) == 2 else None


def command(name):
    if shutil.which(name):
        return "on path"
    if local and shutil.which(name, path=str(local)):
        return "in project"
    if name == "aerender" and any(Path("/Applications").glob("Adobe After Effects */aerender")):
        return "in Applications"
    return None


found = {name: command(name) for name in COMMANDS}
modules = {name: importlib.util.find_spec(name) is not None for name in MODULES}
print(json.dumps({
    "found": {**{n: where for n, where in found.items() if where},
              **{n: "in this Python" for n, ok in modules.items() if ok}},
    "not_found": {**{n: COMMANDS[n] for n, where in found.items() if not where},
                  **{n: MODULES[n] for n, ok in modules.items() if not ok}},
    "note": "Nothing here is required up front. Install a tool only when the skill "
            "beside it is the next step. Found means present, not tested.",
}, indent=2))
