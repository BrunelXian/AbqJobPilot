"""Generate the Chinese pair for each approved English figure. Standard library only."""
import base64
import json
from pathlib import Path
import xml.etree.ElementTree as ET

SRC = Path(__file__).resolve().parent
ASSETS = SRC.parent
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
FIXED = {"MCP", "CLI", "GUI", "Abaqus", "AbqJobPilot"}


def localized(label, labels):
    return label if label in FIXED else labels[label]


def render(stem, theme, copy, labels):
    root = ET.parse(ASSETS / f"{stem}-en-{theme}.svg").getroot()
    root.set("lang", "zh-CN")
    root.set("{http://www.w3.org/XML/1998/namespace}lang", "zh-CN")
    for tag in ("title", "desc"):
        root.find(f"{{{NS}}}{tag}").text = copy[tag]
    for node in root.iter():
        if "aria-label" in node.attrib:
            node.set("aria-label", localized(node.get("aria-label"), labels))
        if node.tag == f"{{{NS}}}text":
            node.text = localized(node.text, labels)
            family = node.get("font-family")
            node.set("font-family", family.replace(", sans-serif", ", ParaInk Han, sans-serif"))
    style = root.find(".//{*}style")
    for weight in (400, 700):
        data = (SRC / "fonts" / f"ParaInkHan-{weight}.woff").read_bytes()
        style.text += (f"\n@font-face{{font-family:'ParaInk Han';font-weight:{weight};"
                       f"src:url(data:font/woff;base64,{base64.b64encode(data).decode('ascii')}) format('woff')}}")
    root.find("{*}metadata").text += "\n" + (SRC / "fonts/WenKai-OFL.txt").read_text(encoding="utf8")
    (ASSETS / f"{stem}-zh-CN-{theme}.svg").write_bytes(ET.tostring(root, encoding="utf-8"))


if __name__ == "__main__":
    catalog = json.loads((SRC / "zh-CN.json").read_text(encoding="utf8"))
    for stem, copy in catalog["figures"].items():
        for theme in ("light", "dark"):
            render(stem, theme, copy, catalog["labels"])
