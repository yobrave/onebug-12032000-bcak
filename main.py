import json, os, pathlib, shutil

MAXC = 1000
ROOT = pathlib.Path(os.path.realpath(__file__)).parent

cake = (ROOT / "entry.txt").read_bytes().decode("utf-8").strip()
if not cake or cake.isspace() or len(cake) > MAXC:
    raise SystemExit("gate rejected the cake")

dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
dest.mkdir(parents=True, exist_ok=True)
shutil.copyfile(ROOT / "entry.txt", dest / "entry.txt")
print(json.dumps({"gate": "pass", "entry_chars": len(cake), "cake_cap": MAXC}))
