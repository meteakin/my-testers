"""Points an Expo app at the isolated server before the build, and turns remote updates off:
an update from the live channel would bring the live server address back.
Usage: python3 scripts/isolated/point_app.py <app dir>"""
import json, pathlib, sys

path = pathlib.Path(sys.argv[1]) / "app.json"
config = json.loads(path.read_text(encoding="utf-8"))
expo = config["expo"]
expo.setdefault("extra", {})["apiUrl"] = "http://10.0.2.2:3000"   # the emulator's name for its host
expo.setdefault("updates", {}).update(enabled=False, checkAutomatically="NEVER")
for plugin in expo["plugins"]:
    if isinstance(plugin, list) and plugin[0] == "expo-build-properties":
        plugin[1].setdefault("android", {})["usesCleartextTraffic"] = True
        break
else:
    sys.exit("expo-build-properties not found: plain http would be refused")
path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
print("App points at the isolated server, remote updates off")
