import json
from html import escape
from pathlib import Path

components = json.loads(Path("architecture.json").read_text())["components"]
modules = json.loads(Path("build/hierarchy.json").read_text())["modules"]
assert set(components) == set(modules)
edges = []
for name, module in modules.items():
    dependencies = {
        cell["type"] for cell in module["cells"].values() if cell["type"] in modules
    }
    assert dependencies == set(components[name]["requires"])
    if not dependencies:
        edges.append(name)
    edges.extend(f"{name} → {dep}" for dep in sorted(dependencies))
rows = "".join(
    f'<text x="20" y="{30 * i + 32}">{escape(edge)}</text>'
    for i, edge in enumerate(edges)
)
Path("build/hierarchy.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{50 + 30 * len(edges)}"><g font-family="monospace" font-size="18">{rows}</g></svg>'
)
