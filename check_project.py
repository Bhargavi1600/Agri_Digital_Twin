"""Run locally before deploying: finds missing packages and missing data/model files."""
import ast
import importlib.util
import pathlib
import re
import sys

root = pathlib.Path(__file__).parent
problems = set()
for path in root.rglob("*.py"):
    if any(part.startswith(".") or "venv" in part for part in path.relative_to(root).parts):
        continue
    source = path.read_text(encoding="utf-8")
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            names = [node.module]
        else:
            continue
        for name in names:
            top = name.split(".")[0]
            if top not in sys.stdlib_module_names and not (root / top).exists() \
                    and not (root / f"{top}.py").exists() and not importlib.util.find_spec(top):
                problems.add(f"{path.name}: package '{top}' is not installed (add to requirements.txt)")
    code = "\n".join(l for l in source.splitlines() if not l.lstrip().startswith("#"))
    for ref in re.findall(r"""["']([^"'\n{}]+\.(?:pkl|csv|h5|joblib))["']""", code):
        if not any(root.rglob(pathlib.Path(ref).name)):
            problems.add(f"{path.name}: file '{ref}' not found")
for name in ["dashboard", "yield_page", "demand_page", "sustainability_page",
             "simulation", "explainability_page"]:
    if not (root / "pages" / f"{name}.py").exists():
        problems.add(f"pages/{name}.py is missing")
print("\n".join(sorted(problems)) or "All good.")
