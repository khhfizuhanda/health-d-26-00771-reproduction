"""Execute the reproduction notebook from its own directory."""
import json
import os
from pathlib import Path

root = Path(__file__).resolve().parent
os.chdir(root)
os.environ.setdefault("MPLBACKEND", "Agg")
notebook = json.loads((root / "reproduce_section_5.ipynb").read_text(encoding="utf-8"))
namespace = {"__name__": "__main__"}
for number, cell in enumerate(notebook["cells"], start=1):
    if cell["cell_type"] == "code":
        print(f"Running cell {number}", flush=True)
        exec(compile("".join(cell["source"]), f"notebook cell {number}", "exec"), namespace)
