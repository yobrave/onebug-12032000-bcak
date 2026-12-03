import json, os, shutil, pathlib

MAXC = 1000
BASE = pathlib.Path(os.path.abspath(__file__)).parent

recipe = (BASE / "entry.txt").read_bytes().decode("utf-8").strip()
assert recipe and not recipe.isspace(), "blank recipe"
assert len(recipe) <= MAXC, "over cap"

outbase = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
pathlib.Path(outbase).mkdir(parents=True, exist_ok=True)
shutil.copyfile(BASE / "entry.txt", pathlib.Path(outbase) / "entry.txt")
print(json.dumps({"entry_chars": len(recipe), "cap": MAXC, "gate": "pass"}))
