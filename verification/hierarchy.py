"""Check module instantiation before synthesis removes hierarchy."""

import json
import subprocess
from pathlib import Path


def dependencies(module, modules):
    return {
        cell["type"] for cell in module["cells"].values() if cell["type"] in modules
    }


def validate(modules, components):
    assert modules.keys() == components.keys(), (
        f"Module mismatch: {modules.keys() ^ components.keys()}"
    )
    graph = []
    for name, module in sorted(modules.items()):
        children = dependencies(module, modules)
        expected = set(components[name]["requires"])
        assert children == expected, (
            f"{name} instantiates {children}, expected {expected}"
        )
        graph.append(json.dumps(name))
        graph.extend(
            f"{json.dumps(name)} -> {json.dumps(child)}" for child in sorted(children)
        )
    return "digraph RTL {\nrankdir=LR\n" + "\n".join(graph) + "\n}"


if __name__ == "__main__":
    modules = json.loads(Path("build/hierarchy.json").read_text())["modules"]
    components = json.loads(Path("architecture.json").read_text())["components"]
    subprocess.run(
        ["dot", "-Tsvg", "-o", "build/hierarchy.svg"],
        input=validate(modules, components),
        text=True,
        check=True,
    )
