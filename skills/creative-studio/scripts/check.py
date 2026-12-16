"""Report tool availability without installing anything or accessing the network."""
import importlib.util
import json
import shutil

tools = ("blender", "ffmpeg", "ffprobe", "node", "npx", "swift", "hyperframes",
         "remotion", "gltf-transform", "aerender")
modules = ("scenedetect", "numpy", "cv2")
print(json.dumps({
    "commands_on_path": {name: shutil.which(name) is not None for name in tools},
    "python_modules_visible": {name: importlib.util.find_spec(name) is not None for name in modules},
}, indent=2))
