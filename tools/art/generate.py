"""Split Blood stdout into five standalone SVG documents."""
from pathlib import Path
import subprocess
from xml.etree import ElementTree

source = Path(__file__).with_name("backgrounds.blood")
output = source.parents[2] / "static" / "art"
names = ["night", "nightfall", "cyber-night", "cyber-night2", "cyber-blood"]
data = subprocess.check_output(["blood", "run", str(source)], text=True)
root = ElementTree.fromstring(f"<art>{data}</art>")
if len(root) != len(names) or any(node.tag != "{http://www.w3.org/2000/svg}svg" for node in root):
    raise ValueError("Expected five SVG documents")
output.mkdir(parents=True, exist_ok=True)
for name, svg in zip(names, data.strip().split("</svg>")[:-1], strict=True):
    (output / f"{name}.svg").write_text(svg.strip() + "</svg>\n")
