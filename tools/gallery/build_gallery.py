#!/usr/bin/env python3
"""Builds the Theme Gallery view: one card for every Perspective component, with default props
taken from the component definitions that ship with Perspective, plus sample content.

    python3 tools/gallery/build_gallery.py [path to perspective-common-*.jar]

Writes tools/gallery/theme-gallery/view.json and resource.json. Copy that folder into a
project's com.inductiveautomation.perspective/views/ to look at a theme with every component.
"""
import json
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "theme-gallery")
DEFAULT_JAR = "/usr/local/ignition/data/jar-cache/com.inductiveautomation.perspective"


def find_jar(arg):
    if arg and os.path.isfile(arg):
        return arg
    folder = arg or DEFAULT_JAR
    for name in sorted(os.listdir(folder)):
        if name.endswith(".jar") and "perspective-common" in name:
            return os.path.join(folder, name)
    raise SystemExit("perspective-common jar not found in " + folder)


def schemas(jar):
    out = {}
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if name.endswith("components.json"):
                for c in json.loads(z.read(name)).get("components", []):
                    out[c["id"]] = c["schema"]
    return out


def defaults(schema, depth=0):
    """The props a new component gets: every "default" in the schema, nested objects filled in."""
    if not isinstance(schema, dict) or depth > 12:
        return None
    if "default" in schema:
        return json.loads(json.dumps(schema["default"]))
    if "example" in schema and depth > 0:
        return json.loads(json.dumps(schema["example"]))
    if "$ref" in schema:
        return {"classes": ""} if "style" in schema["$ref"] else None
    for key in ("anyOf", "oneOf"):
        if key in schema and schema[key]:
            return defaults(schema[key][0], depth + 1)
    if schema.get("type") == "object" and "properties" in schema:
        out = {}
        for k, v in schema["properties"].items():
            d = defaults(v, depth + 1)
            if d is not None:
                out[k] = d
        return out
    return None


def merge(base, extra):
    for k, v in extra.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            merge(base[k], v)
        else:
            base[k] = v
    return base


ITEMS = [
    {"label": {"text": "Wind park", "icon": {"path": "material/air"}}, "items": [
        {"label": {"text": "North"}, "items": []}, {"label": {"text": "Central"}, "items": []}, {"label": {"text": "South"}, "items": []}]},
    {"label": {"text": "Solar field", "icon": {"path": "material/wb_sunny"}}, "items": []},
    {"label": {"text": "Battery", "icon": {"path": "material/battery_charging_full"}}, "items": []},
]
TREE = [{"label": "Wind park", "expanded": True, "icon": {"path": "material/air"}, "data": {}, "items": [
            {"label": n, "expanded": False, "data": {}, "items": [{"label": "T0%d" % (k + 1), "expanded": False, "data": {}, "items": []} for k in range(3)]}
            for n in ("North", "Central", "South")]},
        {"label": "Solar field", "expanded": False, "icon": {"path": "material/wb_sunny"}, "data": {}, "items": []},
        {"label": "Battery", "expanded": False, "icon": {"path": "material/battery_charging_full"}, "data": {}, "items": []}]
MENU = [{"label": l, "target": "", "enabled": True, "icon": {}, "items": [{"label": c, "target": "", "enabled": True, "icon": {}, "items": []} for c in kids]}
        for l, kids in (("Overview", []), ("Turbines", ["North", "Central", "South"]), ("Alarms", []), ("Reports", ["Daily", "Monthly"]))]
STATES = [{"text": t, "value": v, "selectedStyle": {"classes": ""}, "unselectedStyle": {"classes": ""}} for t, v in (("Auto", 1), ("Manual", 2), ("Off", 3))]
ROWS = [{"turbine": "T%02d" % i, "site": ["North", "Central", "South"][i % 3], "status": ["Generating", "Idle", "Fault"][(i * 7) % 3],
         "power": round(1.2 + (i * 0.37) % 2.4, 2), "wind": round(7 + (i * 0.9) % 6, 1)} for i in range(1, 25)]
OPTIONS = [{"value": v, "label": v} for v in ("North site", "Central site", "South site", "Offshore", "Solar field", "Battery")]

# Sample content on top of the defaults: (id, title, width, height, props)
SECTIONS = [
    ("Buttons", [
        ("ia.input.button", "Button, primary", 160, 44, {"text": "Start", "primary": True}),
        ("ia.input.button", "Button, secondary", 160, 44, {"text": "Cancel", "primary": False}),
        ("ia.input.oneshotbutton", "One-shot button", 180, 44, {"readyState": {"text": "Reset alarm"}}),
        ("ia.input.multi-state-button", "Multi-state button", 300, 44, {"orientation": "row", "states": STATES, "controlValue": 1, "indicatorValue": 1}),
        ("ia.navigation.link", "Link", 160, 30, {"text": "Open the manual", "url": "https://docs.inductiveautomation.com"}),
    ]),
    ("Inputs", [
        ("ia.input.text-field", "Text field", 240, 40, {"placeholder": "Turbine name"}),
        ("ia.input.password-field", "Password field", 240, 40, {}),
        ("ia.input.numeric-entry-field", "Numeric entry", 200, 40, {"value": 12.5}),
        ("ia.input.text-area", "Text area", 300, 110, {"text": "Gearbox oil changed. Vibration back to normal after the blade inspection on T04."}),
        ("ia.input.dropdown", "Dropdown", 240, 40, {"options": OPTIONS, "value": "North site"}),
        ("ia.input.dropdown", "Dropdown, multi-select", 300, 40, {"options": OPTIONS, "multiSelect": True, "value": ["North site", "Battery"]}),
        ("ia.input.barcodescannerinput", "Barcode scanner input", 240, 60, {}),
    ]),
    ("Selection", [
        ("ia.input.checkbox", "Checkbox", 200, 36, {"text": "Curtailment active", "selected": True}),
        ("ia.input.checkbox", "Checkbox, off", 200, 36, {"text": "Icing alarm", "selected": False}),
        ("ia.input.radio-group", "Radio group", 260, 110, {"radios": [{"text": "Auto", "value": 1}, {"text": "Manual", "value": 2}, {"text": "Service", "value": 3}], "value": 1}),
        ("ia.input.toggle-switch", "Toggle switch", 120, 36, {"selected": True}),
        ("ia.input.slider", "Slider", 300, 60, {"value": 40, "labels": {"show": True, "interval": 25}}),
    ]),
    ("Date and time", [
        ("ia.input.date-time-input", "Date and time input", 260, 40, {}),
        ("ia.input.date-time-picker", "Date and time picker", 300, 380, {}),
    ]),
    ("Tables and trees", [
        ("ia.display.table", "Table", 620, 320, {"data": ROWS}),
        ("ia.display.tree", "Tree", 260, 320, {"items": TREE}),
        ("ia.display.tag-browse-tree", "Tag browse tree", 300, 320, {}),
        ("ia.display.alarmstatustable", "Alarm status table", 620, 300, {}),
        ("ia.display.alarmjournaltable", "Alarm journal table", 620, 300, {}),
    ]),
    ("Navigation", [
        ("ia.navigation.horizontalmenu", "Horizontal menu", 620, 50, {"items": MENU}),
        ("ia.navigation.menutree", "Menu tree", 260, 260, {"items": ITEMS}),
        ("ia.navigation.navlinks", "Breadcrumb", 300, 40, {}),
    ]),
    ("Containers and layout", [
        ("ia.display.accordion", "Accordion", 320, 260, {}),
        ("ia.container.tab", "Tab container, classic", 420, 200, {"tabs": ["Overview", "Turbines", "Alarms"], "menuType": "classic"}),
        ("ia.container.tab", "Tab container, modern", 420, 200, {"tabs": ["Overview", "Turbines", "Alarms"], "menuType": "modern"}),
        ("ia.container.split", "Split container", 420, 200, {}),
        ("ia.display.dashboard", "Dashboard", 420, 220, {}),
        ("ia.display.carousel", "Carousel", 420, 200, {}),
    ]),
    ("Display", [
        ("ia.display.label", "Label", 240, 30, {"text": "Park output 142.6 MW"}),
        ("ia.display.markdown", "Markdown", 320, 140, {"source": "### Shift notes\n- T07 fault, crew on the way\n- **Curtailment** until 18:00\n\n`grid ok`"}),
        ("ia.display.icon", "Icon", 60, 60, {"path": "material/air"}),
        ("ia.display.progress", "Progress bar", 300, 40, {"value": 64}),
        ("ia.display.led-display", "LED display", 240, 70, {"value": "142.6"}),
        ("ia.display.sparkline", "Sparkline", 240, 70, {"points": [3, 5, 4, 7, 6, 9, 8, 11, 9, 12, 10, 13]}),
        ("ia.display.cylindrical-tank", "Cylindrical tank", 140, 200, {"value": 62}),
        ("ia.display.thermometer", "Thermometer", 120, 220, {"value": 47}),
        ("ia.display.linear-scale", "Linear scale", 120, 220, {}),
        ("ia.display.moving-analog-indicator", "Moving analog indicator", 140, 240, {}),
        ("ia.display.equipmentschedule", "Equipment schedule", 620, 260, {}),
        ("ia.input.signature-pad", "Signature pad", 320, 180, {}),
        ("ia.input.fileupload", "File upload", 320, 160, {}),
    ]),
    ("Charts (built in)", [
        ("ia.chart.powerchart", "Power chart", 620, 320, {}),
        ("ia.chart.timeseries", "Time series chart", 620, 280, {}),
        ("ia.chart.xy", "XY chart", 420, 280, {}),
        ("ia.chart.pie", "Pie chart", 300, 280, {}),
        ("ia.chart.gauge", "Gauge", 260, 260, {"value": 64}),
        ("ia.chart.simple-gauge", "Simple gauge", 220, 220, {"value": 64}),
    ]),
    ("Symbols", [
        ("ia.symbol.motor", "Motor", 120, 120, {}),
        ("ia.symbol.pump", "Pump", 120, 120, {}),
        ("ia.symbol.valve", "Valve", 120, 120, {}),
        ("ia.symbol.vessel", "Vessel", 120, 160, {}),
        ("ia.symbol.sensor", "Sensor", 120, 120, {}),
    ]),
]

THEMES = ["vyro-dark", "vyro-light", "vyro-tight-dark", "vyro-tight-light", "dark", "light"]


def card(i, cid, title, w, h, extra, schema):
    props = merge(defaults(schema) or {}, extra)
    comp = {"meta": {"name": "c%d" % i}, "type": cid, "position": {"shrink": 0, "basis": "%dpx" % h}, "props": props}
    if cid in ("ia.container.tab", "ia.container.split"):
        kids = []
        for n in range(2 if cid == "ia.container.split" else 3):
            kids.append({"meta": {"name": "p%d" % n}, "type": "ia.container.flex", "position": {"tabIndex": n} if cid == "ia.container.tab" else {},
                         "props": {"direction": "column", "style": {"padding": "12px"}},
                         "children": [{"meta": {"name": "t"}, "type": "ia.display.label", "position": {"shrink": 0},
                                       "props": {"text": ["Overview", "Turbines", "Alarms"][n] + " content"}}]})
        comp["children"] = kids
    return {
        "meta": {"name": "card%d" % i},
        "type": "ia.container.flex",
        "position": {"shrink": 0, "basis": "%dpx" % (w + 32)},
        "props": {"direction": "column", "style": {"classes": "container-card", "padding": "12px 16px", "gap": "8px"}},
        "children": [
            {"meta": {"name": "title"}, "type": "ia.display.label", "position": {"shrink": 0},
             "props": {"text": title, "style": {"fontSize": "12px", "fontWeight": "600", "opacity": 0.7}}},
            comp,
        ],
    }


def build(jar):
    sc = schemas(jar)
    sections = []
    i = 0
    for name, items in SECTIONS:
        cards = []
        for cid, title, w, h, extra in items:
            if cid not in sc:
                continue
            i += 1
            cards.append(card(i, cid, title, w, h, extra, sc[cid]))
        sections.append({"meta": {"name": "head_" + name.split()[0]}, "type": "ia.display.label", "position": {"shrink": 0},
                         "props": {"text": name, "style": {"fontSize": "22px", "fontWeight": "600", "margin": "18px 0 4px"}}})
        sections.append({"meta": {"name": "sec_" + name.split()[0]}, "type": "ia.container.flex", "position": {"shrink": 0},
                         "props": {"direction": "row", "wrap": "wrap", "alignItems": "flex-start", "style": {"gap": "12px"}}, "children": cards})
    theme = {
        "meta": {"name": "theme"}, "type": "ia.input.dropdown", "position": {"shrink": 0, "basis": "220px"},
        "props": {"options": [{"value": t, "label": t} for t in THEMES], "showClearIcon": False},
        "propConfig": {"props.value": {"binding": {"config": {"expression": "{session.props.theme}"}, "type": "expr"},
                                       "onChange": {"enabled": None, "script": "\tif origin == 'Browser' and currentValue and currentValue.value:\n\t\tsystem.perspective.setTheme(currentValue.value)"}}},
    }
    header = {"meta": {"name": "header"}, "type": "ia.container.flex", "position": {"shrink": 0},
              "props": {"direction": "row", "alignItems": "center", "style": {"gap": "16px"}},
              "children": [{"meta": {"name": "h1"}, "type": "ia.display.label", "position": {"grow": 1},
                            "props": {"text": "Theme gallery: every Perspective component", "style": {"fontSize": "28px", "fontWeight": "600"}}}, theme]}
    root = {"meta": {"name": "root"}, "type": "ia.container.flex",
            "props": {"direction": "column", "style": {"padding": "24px", "overflow": "auto", "gap": "8px"}},
            "children": [header] + sections}
    return {"custom": {}, "params": {}, "props": {"defaultSize": {"width": 1600, "height": 1000}}, "root": root}, i


def main():
    jar = find_jar(sys.argv[1] if len(sys.argv) > 1 else None)
    view, n = build(jar)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "view.json"), "w") as f:
        json.dump(view, f, indent=2)
        f.write("\n")
    with open(os.path.join(OUT, "resource.json"), "w") as f:
        json.dump({"scope": "G", "version": 1, "restricted": False, "overridable": True, "files": ["view.json"],
                   "attributes": {"lastModification": {"actor": "external", "timestamp": "2026-11-25T00:00:00Z"}}}, f, indent=2)
        f.write("\n")
    print("wrote %s with %d components" % (OUT, n))


if __name__ == "__main__":
    main()
