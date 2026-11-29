#!/usr/bin/env python3
"""Packages vyro-light and vyro-dark as Ignition 8.3 theme resources.

8.1 reads themes as plain files under data/modules/com.inductiveautomation.perspective/themes.
8.3 keeps each theme as a config resource folder (config.json, resource.json and the CSS) under
data/config/resources/core/com.inductiveautomation.perspective/themes/<name>/. This script writes
those folders to dist/8.3/<name>/, each self-contained (the shared components.css is copied in),
so they can be copied into a Gateway or a Docker container as they are:

    python3 tools/build_83_themes.py
    docker cp dist/8.3/vyro-dark  <container>:<data>/config/resources/core/com.inductiveautomation.perspective/themes/
    (then chown to the ignition user and restart the Gateway, or scan config resources)
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEMES = ROOT / "themes"
OUT = ROOT / "dist" / "8.3"

DESCRIPTIONS = {
    "vyro-light": "Vyro Light: calm light theme with soft cards, rounder corners and quiet scrollbars.",
    "vyro-dark": "Vyro Dark: calm dark theme with soft cards, rounder corners and quiet scrollbars.",
}


def build(name: str) -> None:
    source = THEMES / name
    target = OUT / name
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    shutil.copy(source / "variables.css", target / "variables.css")
    shutil.copy(THEMES / "vyro" / "components.css", target / "components.css")
    # The 8.3 built-in light theme carries every component rule; Vyro replaces the color system
    # and adds its component rules on top, in the same order as the 8.1 entry file.
    (target / "index.css").write_text(
        '@import "../light/index.css";\n@import "./variables.css";\n@import "./components.css";\n'
    )
    (target / "config.json").write_text(json.dumps({"entrypoint": "index.css", "isPrivate": False}, indent=2) + "\n")
    resource = {
        "scope": "G",
        "description": DESCRIPTIONS[name],
        "version": 1,
        "restricted": False,
        "overridable": True,
        "files": ["components.css", "config.json", "index.css", "variables.css"],
        "attributes": {},
    }
    (target / "resource.json").write_text(json.dumps(resource, indent=2) + "\n")
    print(f"wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    for theme in DESCRIPTIONS:
        build(theme)
