from __future__ import annotations

import argparse
import json
import shutil
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image


CANVAS_W = 1800
CANVAS_H = 600


PALETTE = {
    "text": "#1F2933",
    "neutral": "#4D5E6E",
    "light": "#F7F9FC",
    "module": "#FFFFFF",
    "blue": "#0F4D92",
    "blue_light": "#EAF2FB",
    "teal": "#42949E",
    "teal_light": "#E7F5F4",
    "green": "#2F8A53",
    "green_light": "#E9F7EF",
    "purple": "#5B3A8E",
    "purple_light": "#EEE8FA",
    "gold": "#A87400",
    "gold_light": "#FFF5D6",
    "red": "#B64342",
    "grid": "#D7E1EA",
}


OUT_DIR = Path(__file__).resolve().parent
ASSET_DIR = OUT_DIR / "assets" / "svg"
REFERENCE_CROP_DIR = OUT_DIR / "reference-crops"
RENDERED_GLYPH_DIR = OUT_DIR / "rendered-glyphs"
GLYPH_COMPARE_DIR = OUT_DIR / "glyph-comparison"
EXPORT_DIR = OUT_DIR / "exports"


REFERENCE_COPY = OUT_DIR / "reference-protenix-pipeline-imagegen.png"
DRAWIO_PATH = OUT_DIR / "protenix-protein-design-pipeline.drawio"
REGIONS_PATH = OUT_DIR / "regions.json"
NOTES_PATH = OUT_DIR / "trace-notes.md"


def svg_root(width: int, height: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">{body}</svg>\n'
    )


def protein_target_svg() -> str:
    return svg_root(
        180,
        115,
        f"""
<rect x="1" y="1" width="178" height="113" rx="10" fill="none" stroke="none"/>
<path d="M20 70 C28 38,48 32,62 48 S88 78,104 48 S136 28,154 58"
      fill="none" stroke="{PALETTE['blue']}" stroke-width="4.5" stroke-linecap="round"/>
<path d="M28 86 C45 76,55 91,72 80 C94 66,108 93,132 76 C146 66,152 82,162 73"
      fill="none" stroke="#6FA4D4" stroke-width="3.2" stroke-linecap="round"/>
<g fill="#9DC3E6" stroke="{PALETTE['blue']}" stroke-width="1.6">
  <path d="M46 35 l18 10 l-18 10 z"/>
  <path d="M70 56 l20 10 l-20 10 z"/>
  <path d="M104 42 l18 10 l-18 10 z"/>
  <path d="M126 64 l18 10 l-18 10 z"/>
</g>
<g fill="#FFFFFF" stroke="{PALETTE['blue']}" stroke-width="2">
  <circle cx="58" cy="33" r="10"/>
  <circle cx="137" cy="38" r="9"/>
</g>
""",
    )


def dna_target_svg() -> str:
    links = []
    for x in range(22, 160, 22):
        links.append(
            f'<line x1="{x}" y1="{36 + ((x // 22) % 2) * 20}" '
            f'x2="{x}" y2="{76 - ((x // 22) % 2) * 20}" '
            f'stroke="#B8A6D9" stroke-width="3" stroke-linecap="round"/>'
        )
    return svg_root(
        180,
        95,
        f"""
<rect x="1" y="1" width="178" height="93" rx="10" fill="none" stroke="none"/>
<path d="M16 34 C44 8,66 84,94 58 S142 8,164 34" fill="none"
      stroke="{PALETTE['purple']}" stroke-width="4" stroke-linecap="round"/>
<path d="M16 76 C44 100,66 24,94 50 S142 100,164 76" fill="none"
      stroke="{PALETTE['purple']}" stroke-width="4" stroke-linecap="round"/>
{''.join(links)}
""",
    )


def binder_redesign_svg() -> str:
    rects = []
    colors = ["#2B8C6C", "#4DA88A", "#91CAB8", "#C7E5DB"]
    for row in range(5):
        for col in range(8):
            color = colors[(row + col * 2) % len(colors)]
            rects.append(
                f'<rect x="{18 + col * 17}" y="{18 + row * 17}" width="15" height="15" '
                f'fill="{color}" stroke="#FFFFFF" stroke-width="1"/>'
            )
    return svg_root(
        170,
        130,
        f"""
<rect x="1" y="1" width="168" height="128" rx="10" fill="none" stroke="none"/>
<g>{''.join(rects)}</g>
<path d="M18 112 H150" stroke="{PALETTE['green']}" stroke-width="2"/>
<g stroke="{PALETTE['green']}" stroke-width="2" fill="none">
  <path d="M30 103 v18"/>
  <path d="M58 103 v18"/>
  <path d="M86 103 v18"/>
  <path d="M114 103 v18"/>
  <path d="M142 103 v18"/>
</g>
""",
    )


def protenix_inference_svg() -> str:
    return svg_root(
        190,
        150,
        f"""
<rect x="1" y="1" width="188" height="148" rx="10" fill="none" stroke="none"/>
<path d="M34 61 C34 45,48 35,62 38 C68 24,88 18,102 31 C112 27,127 32,132 46
         C149 47,160 60,160 76 C160 93,146 105,128 105 H54 C40 105,28 95,28 82
         C28 72,31 66,34 61 Z"
      fill="{PALETTE['purple_light']}" stroke="{PALETTE['purple']}" stroke-width="3"/>
<rect x="45" y="92" width="112" height="45" rx="7" fill="#8E75B8"
      stroke="{PALETTE['purple']}" stroke-width="3"/>
<g fill="#E8E1F4" stroke="{PALETTE['purple']}" stroke-width="2">
  <circle cx="82" cy="115" r="15"/>
  <circle cx="122" cy="115" r="15"/>
</g>
<g stroke="{PALETTE['purple']}" stroke-width="2">
  <line x1="82" y1="100" x2="82" y2="130"/>
  <line x1="67" y1="115" x2="97" y2="115"/>
  <line x1="122" y1="100" x2="122" y2="130"/>
  <line x1="107" y1="115" x2="137" y2="115"/>
</g>
<line x1="94" y1="105" x2="94" y2="82" stroke="{PALETTE['neutral']}" stroke-width="2"/>
<g stroke="{PALETTE['purple']}" stroke-width="3">
  <line x1="41" y1="102" x2="30" y2="102"/>
  <line x1="41" y1="117" x2="30" y2="117"/>
  <line x1="41" y1="132" x2="30" y2="132"/>
</g>
""",
    )


def protein_complex_svg() -> str:
    return svg_root(
        240,
        200,
        f"""
<rect x="1" y="1" width="238" height="198" rx="10" fill="none" stroke="none"/>
<path d="M35 125 C48 82,62 62,84 79 C105 95,101 125,122 120
         C143 115,145 70,168 72 C194 74,207 107,196 137"
      fill="none" stroke="{PALETTE['blue']}" stroke-width="5" stroke-linecap="round"/>
<path d="M101 76 C121 43,151 41,160 70 C167 95,139 115,156 142
         C171 166,204 153,209 122"
      fill="none" stroke="{PALETTE['purple']}" stroke-width="5" stroke-linecap="round"/>
<g fill="#9DC3E6" stroke="{PALETTE['blue']}" stroke-width="1.5">
  <path d="M56 80 l22 12 l-22 12 z"/>
  <path d="M78 113 l25 12 l-25 12 z"/>
  <path d="M40 128 l24 12 l-24 12 z"/>
</g>
<g fill="#B8A6D9" stroke="{PALETTE['purple']}" stroke-width="1.5">
  <path d="M136 62 l22 12 l-22 12 z"/>
  <path d="M160 100 l25 12 l-25 12 z"/>
  <path d="M175 136 l23 12 l-23 12 z"/>
</g>
<rect x="218" y="38" width="10" height="128" fill="#FFFFFF" stroke="{PALETTE['neutral']}" stroke-width="1"/>
<rect x="218" y="38" width="10" height="38" fill="#1F70B7" stroke="none"/>
<rect x="218" y="76" width="10" height="42" fill="#F8F3E6" stroke="none"/>
<rect x="218" y="118" width="10" height="48" fill="#D94B3D" stroke="none"/>
""",
    )


def confidence_filter_svg() -> str:
    bars = []
    for x, h in [(112, 28), (130, 44), (148, 68), (166, 36), (184, 24)]:
        bars.append(
            f'<rect x="{x}" y="{86 - h}" width="12" height="{h}" fill="#7FC8BD" '
            f'stroke="{PALETTE["teal"]}" stroke-width="1.4"/>'
        )
    heat = []
    for r in range(4):
        for c in range(4):
            opacity = 0.22 + 0.14 * ((r + c) % 4)
            if r == c:
                opacity = 0.78
            heat.append(
                f'<rect x="{112 + c * 21}" y="{108 + r * 21}" width="20" height="20" '
                f'fill="{PALETTE["teal"]}" opacity="{opacity:.2f}" stroke="{PALETTE["teal"]}" stroke-width="1"/>'
            )
    return svg_root(
        230,
        210,
        f"""
<rect x="1" y="1" width="228" height="208" rx="10" fill="none" stroke="none"/>
<g>{''.join(bars)}</g>
<line x1="156" y1="18" x2="156" y2="95" stroke="#6B7280" stroke-width="2" stroke-dasharray="7 6"/>
<g>{''.join(heat)}</g>
<line x1="112" y1="108" x2="196" y2="192" stroke="{PALETTE['teal']}" stroke-width="2.5"/>
<line x1="156" y1="108" x2="156" y2="192" stroke="#6B7280" stroke-width="2" stroke-dasharray="7 6"/>
<g fill="{PALETTE['green_light']}" stroke="{PALETTE['green']}" stroke-width="3">
  <circle cx="216" cy="52" r="15"/>
  <circle cx="216" cy="134" r="15"/>
</g>
<path d="M208 52 l6 6 l11 -13" fill="none" stroke="{PALETTE['green']}" stroke-width="3" stroke-linecap="round"/>
<path d="M208 134 l6 6 l11 -13" fill="none" stroke="{PALETTE['green']}" stroke-width="3" stroke-linecap="round"/>
<rect x="112" y="180" width="82" height="12" rx="4" fill="#A7DAD4" stroke="{PALETTE['teal']}" stroke-width="2"/>
<rect x="173" y="175" width="13" height="22" rx="2" fill="#6CBDB4" stroke="{PALETTE['teal']}" stroke-width="1.5"/>
""",
    )


def output_files_svg() -> str:
    docs = []
    for i, stroke in enumerate([PALETTE["gold"], "#C15C1A", PALETTE["purple"]]):
        x = 8 + i * 67
        docs.append(
            f"""
<path d="M{x} 12 H{x + 48} L{x + 62} 26 V103 H{x} Z" fill="#FFFFFF" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/>
<path d="M{x + 48} 12 V27 H{x + 62}" fill="none" stroke="{stroke}" stroke-width="3"/>
<line x1="{x + 12}" y1="68" x2="{x + 50}" y2="68" stroke="{stroke}" stroke-width="2"/>
<line x1="{x + 12}" y1="82" x2="{x + 42}" y2="82" stroke="{stroke}" stroke-width="2"/>
"""
        )
    return svg_root(208, 118, f"<rect x=\"1\" y=\"1\" width=\"206\" height=\"116\" rx=\"8\" fill=\"none\" stroke=\"none\"/>{''.join(docs)}")


def af3_validation_svg() -> str:
    return svg_root(
        275,
        95,
        f"""
<rect x="1" y="1" width="273" height="93" rx="10" fill="none" stroke="none"/>
<path d="M28 52 C28 39,40 30,51 33 C56 23,72 19,83 29 C93 27,104 35,106 47
         C120 49,130 59,130 72 C130 84,120 91,106 91 H45 C34 91,25 83,25 72
         C25 63,26 57,28 52 Z"
      fill="#B7D7F2" stroke="{PALETTE['blue']}" stroke-width="3"/>
<line x1="145" y1="62" x2="175" y2="62" stroke="{PALETTE['neutral']}" stroke-width="2.5"/>
<path d="M178 62 l-8 -5 v10 z" fill="{PALETTE['neutral']}"/>
<path d="M190 70 C199 45,215 40,226 53 C235 65,226 83,242 83 C252 83,257 72,252 64"
      fill="none" stroke="{PALETTE['blue']}" stroke-width="4" stroke-linecap="round"/>
<path d="M214 47 C226 28,246 30,250 50 C253 66,236 77,247 88"
      fill="none" stroke="{PALETTE['purple']}" stroke-width="4" stroke-linecap="round"/>
<g fill="#9DC3E6" stroke="{PALETTE['blue']}" stroke-width="1.2">
  <path d="M197 48 l16 8 l-16 8 z"/>
  <path d="M207 72 l16 8 l-16 8 z"/>
</g>
<g fill="#B8A6D9" stroke="{PALETTE['purple']}" stroke-width="1.2">
  <path d="M232 42 l15 8 l-15 8 z"/>
  <path d="M240 66 l17 8 l-17 8 z"/>
</g>
""",
    )


SVG_BUILDERS = {
    "protein-target": protein_target_svg,
    "dna-target": dna_target_svg,
    "binder-redesign": binder_redesign_svg,
    "protenix-inference": protenix_inference_svg,
    "protein-complex": protein_complex_svg,
    "confidence-filter": confidence_filter_svg,
    "output-files": output_files_svg,
    "af3-validation": af3_validation_svg,
}


GLYPH_BBOXES = {
    "protein-target": [60, 180, 180, 90],
    "dna-target": [60, 340, 180, 80],
    "binder-redesign": [370, 180, 170, 120],
    "protenix-inference": [680, 200, 190, 150],
    "protein-complex": [850, 180, 210, 180],
    "confidence-filter": [1320, 150, 150, 220],
    "output-files": [1550, 150, 210, 120],
    "af3-validation": [1430, 490, 270, 60],
}


REGIONS = [
    {"name": "target inputs", "bbox": [30, 70, 240, 380]},
    {"name": "LigandMPNN redesign", "bbox": [330, 70, 260, 380]},
    {"name": "Protenix inference and confidence", "bbox": [640, 70, 480, 380]},
    {"name": "confidence filtering", "bbox": [1170, 70, 310, 380]},
    {"name": "high-confidence outputs", "bbox": [1530, 70, 240, 300]},
    {"name": "optional AF3 validation", "bbox": [1390, 410, 360, 150]},
    {"name": "iterative redesign loop", "bbox": [440, 460, 900, 100]},
]


def ensure_dirs() -> None:
    for path in [ASSET_DIR, REFERENCE_CROP_DIR, RENDERED_GLYPH_DIR, GLYPH_COMPARE_DIR, EXPORT_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def write_svgs() -> dict[str, Path]:
    paths = {}
    for name, builder in SVG_BUILDERS.items():
        path = ASSET_DIR / f"{name}.svg"
        path.write_text(builder().strip() + "\n", encoding="utf-8")
        paths[name] = path
    return paths


def data_uri(path: Path) -> str:
    svg = path.read_text(encoding="utf-8")
    encoded = urllib.parse.quote(svg, safe="/:,_-.()")
    return "data:image/svg+xml," + encoded


def cell(root: ET.Element, cell_id: str, value: str, style: str, x: int, y: int, w: int, h: int) -> None:
    c = ET.SubElement(
        root,
        "mxCell",
        {
            "id": cell_id,
            "value": value,
            "style": style,
            "vertex": "1",
            "parent": "1",
        },
    )
    ET.SubElement(c, "mxGeometry", {"x": str(x), "y": str(y), "width": str(w), "height": str(h), "as": "geometry"})


def port(root: ET.Element, cell_id: str, x: int, y: int) -> None:
    cell(
        root,
        cell_id,
        "",
        "ellipse;html=1;strokeColor=none;fillColor=none;resizable=0;movable=0;",
        x - 3,
        y - 3,
        6,
        6,
    )


def edge(
    root: ET.Element,
    cell_id: str,
    source: str,
    target: str,
    style: str,
    points: list[tuple[int, int]] | None = None,
) -> None:
    c = ET.SubElement(
        root,
        "mxCell",
        {
            "id": cell_id,
            "value": "",
            "style": style,
            "edge": "1",
            "parent": "1",
            "source": source,
            "target": target,
        },
    )
    geom = ET.SubElement(c, "mxGeometry", {"relative": "1", "as": "geometry"})
    if points:
        arr = ET.SubElement(geom, "Array", {"as": "points"})
        for x, y in points:
            ET.SubElement(arr, "mxPoint", {"x": str(x), "y": str(y)})


def label(root: ET.Element, cell_id: str, value: str, x: int, y: int, w: int, h: int, size: int = 12, bold: bool = False, color: str | None = None) -> None:
    style = (
        "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;"
        f"whiteSpace=wrap;rounded=0;fontFamily=Arial;fontSize={size};fontColor={color or PALETTE['text']};"
        f"fontStyle={1 if bold else 0};spacing=2;"
    )
    cell(root, cell_id, value, style, x, y, w, h)


def module(root: ET.Element, cell_id: str, x: int, y: int, w: int, h: int, stroke: str, header: str) -> None:
    style = (
        "rounded=1;whiteSpace=wrap;html=1;arcSize=7;fillColor=#FFFFFF;"
        f"strokeColor={stroke};strokeWidth=2;fontColor={PALETTE['text']};fontFamily=Arial;fontSize=12;spacing=8;"
    )
    cell(root, cell_id, "", style, x, y, w, h)
    label(root, f"{cell_id}-header", header, x + 10, y + 20, w - 20, 40, 15, True, stroke)
    cell(
        root,
        f"{cell_id}-rule",
        "",
        f"shape=line;html=1;strokeColor={PALETTE['grid']};strokeWidth=1;",
        x + 20,
        y + 70,
        w - 40,
        1,
    )


def image_cell(root: ET.Element, cell_id: str, svg_path: Path, x: int, y: int, w: int, h: int) -> None:
    style = (
        "shape=image;html=1;verticalLabelPosition=bottom;verticalAlign=top;"
        "imageAspect=0;aspect=fixed;imageBackground=none;imageBorder=none;"
        f"image={data_uri(svg_path)};"
    )
    cell(root, cell_id, "", style, x, y, w, h)


def build_drawio(svg_paths: dict[str, Path]) -> None:
    mxfile = ET.Element(
        "mxfile",
        {
            "host": "app.diagrams.net",
            "modified": "2026-07-02T00:00:00.000Z",
            "agent": "Codex",
            "version": "24.7.17",
            "type": "device",
        },
    )
    diagram = ET.SubElement(mxfile, "diagram", {"id": "protenix-pipeline", "name": "Protenix pipeline"})
    model = ET.SubElement(
        diagram,
        "mxGraphModel",
        {
            "dx": "1800",
            "dy": "600",
            "grid": "1",
            "gridSize": "10",
            "guides": "1",
            "tooltips": "1",
            "connect": "1",
            "arrows": "1",
            "fold": "1",
            "page": "1",
            "pageScale": "1",
            "pageWidth": str(CANVAS_W),
            "pageHeight": str(CANVAS_H),
            "math": "1",
            "shadow": "0",
        },
    )
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

    cell(root, "background-anchor-top-left", "", "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=none;", 0, 0, 10, 10)
    cell(root, "background-anchor-bottom-right", "", "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=none;", CANVAS_W - 12, CANVAS_H - 12, 10, 10)

    module(root, "module-input", 30, 70, 240, 380, PALETTE["blue"], "1. Target inputs")
    module(root, "module-redesign", 330, 70, 260, 380, PALETTE["green"], "2. Binder redesign")
    module(root, "module-protenix", 640, 70, 480, 380, PALETTE["purple"], "3. Structure and confidence")
    module(root, "module-filter", 1170, 70, 310, 380, PALETTE["teal"], "4. Confidence filtering")
    module(root, "module-output", 1530, 70, 240, 300, PALETTE["gold"], "5. Output")
    module(root, "module-af3", 1390, 410, 360, 150, "#4E86C6", "6. Optional validation<br>AlphaFold3 validation")

    image_cell(root, "glyph-protein-target", svg_paths["protein-target"], *GLYPH_BBOXES["protein-target"])
    image_cell(root, "glyph-dna-target", svg_paths["dna-target"], *GLYPH_BBOXES["dna-target"])
    label(root, "label-protein-target", "Protein target", 60, 150, 180, 20, 13, True, PALETTE["blue"])
    label(root, "label-dna-target", "DNA or nucleic-acid target", 50, 310, 200, 20, 12, True, PALETTE["purple"])

    image_cell(root, "glyph-binder-redesign", svg_paths["binder-redesign"], *GLYPH_BBOXES["binder-redesign"])
    label(root, "label-redesign-subtitle", "LigandMPNN", 370, 150, 170, 20, 13, True, PALETTE["green"])
    label(root, "label-seq-letters", "A C D E F G H I K L ...", 370, 310, 180, 20, 12, False, PALETTE["green"])
    label(root, "label-binder-sequences", "Binder sequences", 360, 370, 210, 30, 14, True, PALETTE["green"])

    image_cell(root, "glyph-protenix-inference", svg_paths["protenix-inference"], *GLYPH_BBOXES["protenix-inference"])
    image_cell(root, "glyph-protein-complex", svg_paths["protein-complex"], *GLYPH_BBOXES["protein-complex"])
    label(root, "label-protenix", "Protenix", 800, 150, 160, 20, 14, True, PALETTE["purple"])
    label(root, "label-gpu", "Model inference (GPU)", 670, 370, 210, 30, 12, False, PALETTE["purple"])
    label(root, "label-structure", "Predicted binder-target complex", 830, 370, 280, 30, 12, False, PALETTE["purple"])
    label(root, "label-high", "High", 1070, 170, 40, 20, 11, False, PALETTE["text"])
    label(root, "label-low", "Low", 1070, 320, 40, 20, 11, False, PALETTE["text"])

    image_cell(root, "glyph-confidence-filter", svg_paths["confidence-filter"], *GLYPH_BBOXES["confidence-filter"])
    label(root, "label-filter-iptm", "ipTM >= 0.80", 1190, 160, 120, 20, 12, True, PALETTE["teal"])
    label(root, "label-filter-plddt", "pLDDT >= 0.80", 1190, 230, 120, 20, 12, True, PALETTE["teal"])
    label(root, "label-filter-alanine", "alanine <= 0.20", 1180, 340, 130, 20, 12, True, PALETTE["teal"])

    image_cell(root, "glyph-output-files", svg_paths["output-files"], *GLYPH_BBOXES["output-files"])
    label(root, "label-file-yaml", "YAML", 1550, 280, 60, 20, 13, True, PALETTE["gold"])
    label(root, "label-file-cif", "CIF", 1620, 280, 60, 20, 13, True, "#C15C1A")
    label(root, "label-file-json", "JSON", 1680, 280, 70, 20, 13, True, PALETTE["purple"])
    label(root, "label-output-desc", "high ipTM / pLDDT hits", 1550, 320, 210, 30, 13, True, PALETTE["gold"])

    image_cell(root, "glyph-af3-validation", svg_paths["af3-validation"], *GLYPH_BBOXES["af3-validation"])

    for pid, x, y in [
        ("port-input-out", 285, 250),
        ("port-redesign-in", 315, 250),
        ("port-redesign-out", 605, 250),
        ("port-protenix-in", 625, 250),
        ("port-protenix-out", 1135, 250),
        ("port-filter-in", 1155, 250),
        ("port-filter-out", 1495, 250),
        ("port-output-in", 1515, 250),
        ("port-filter-bottom", 1330, 465),
        ("port-redesign-bottom", 460, 465),
        ("port-af3-in", 1375, 500),
        ("port-af3-out", 1765, 500),
        ("port-output-optional", 1785, 300),
    ]:
        port(root, pid, x, y)

    primary = (
        f"edgeStyle=orthogonalEdgeStyle;endArrow=block;html=1;rounded=0;orthogonalLoop=1;"
        f"jettySize=auto;strokeColor={PALETTE['text']};strokeWidth=2.4;"
    )
    secondary = (
        "edgeStyle=orthogonalEdgeStyle;endArrow=block;html=1;rounded=0;dashed=1;dashPattern=6 5;"
        f"orthogonalLoop=1;jettySize=auto;strokeColor=#767676;strokeWidth=2;"
    )
    feedback = (
        f"edgeStyle=orthogonalEdgeStyle;endArrow=block;html=1;rounded=1;orthogonalLoop=1;"
        f"jettySize=auto;strokeColor={PALETTE['text']};strokeWidth=2.4;"
    )

    edge(root, "edge-input-redesign", "port-input-out", "port-redesign-in", primary)
    edge(root, "edge-redesign-protenix", "port-redesign-out", "port-protenix-in", primary)
    edge(root, "edge-protenix-filter", "port-protenix-out", "port-filter-in", primary)
    edge(root, "edge-filter-output", "port-filter-out", "port-output-in", primary)
    edge(root, "edge-filter-redesign-loop", "port-filter-bottom", "port-redesign-bottom", feedback)
    edge(root, "edge-filter-af3", "port-filter-bottom", "port-af3-in", secondary, [(1330, 500)])
    edge(root, "edge-af3-output", "port-af3-out", "port-output-optional", secondary, [(1785, 500)])
    label(root, "label-loop", "Iterative redesign loop", 660, 490, 300, 20, 14, True, PALETTE["purple"])
    label(root, "label-optional", "optional", 1240, 470, 80, 20, 12, False, "#767676")

    ET.indent(mxfile, space="  ")
    tree = ET.ElementTree(mxfile)
    tree.write(DRAWIO_PATH, encoding="utf-8", xml_declaration=True)


def copy_reference(reference: Path | None) -> None:
    if reference is None:
        return
    if not reference.exists():
        raise FileNotFoundError(reference)
    shutil.copy2(reference, REFERENCE_COPY)


def scale_bbox(bbox: list[int], img_w: int, img_h: int) -> tuple[int, int, int, int]:
    sx = img_w / CANVAS_W
    sy = img_h / CANVAS_H
    x, y, w, h = bbox
    return (
        max(0, round(x * sx)),
        max(0, round(y * sy)),
        min(img_w, round((x + w) * sx)),
        min(img_h, round((y + h) * sy)),
    )


def crop_reference() -> None:
    if not REFERENCE_COPY.exists():
        return
    image = Image.open(REFERENCE_COPY).convert("RGB")
    for name, bbox in GLYPH_BBOXES.items():
        image.crop(scale_bbox(bbox, image.width, image.height)).save(REFERENCE_CROP_DIR / f"{name}.png")


def crop_rendered(candidate_png: Path) -> None:
    if not candidate_png.exists():
        raise FileNotFoundError(candidate_png)
    image = Image.open(candidate_png).convert("RGB")
    for name, bbox in GLYPH_BBOXES.items():
        image.crop(scale_bbox(bbox, image.width, image.height)).save(RENDERED_GLYPH_DIR / f"{name}.png")


def write_regions() -> None:
    if REFERENCE_COPY.exists():
        image = Image.open(REFERENCE_COPY)
        regions = []
        for region in REGIONS:
            x0, y0, x1, y1 = scale_bbox(region["bbox"], image.width, image.height)
            regions.append({"name": region["name"], "bbox": [x0, y0, x1 - x0, y1 - y0]})
    else:
        regions = REGIONS
    REGIONS_PATH.write_text(json.dumps(regions, indent=2), encoding="utf-8")


def write_notes() -> None:
    lines = [
        "# Protenix Protein Design Pipeline Trace Notes",
        "",
        "Scientific message: iterative binder design combines target inputs, LigandMPNN sequence redesign, Protenix structure/confidence prediction, confidence filtering, and optional AF3 validation to select high-confidence binder candidates.",
        "Figure type: computational protein-design pipeline.",
        "Audience/journal style: publication-style scientific schematic, restrained Nature-style palette.",
        "Final output: editable draw.io source plus SVG/PNG preview.",
        "Reference image role: layout and hierarchy guide only; final diagram is rebuilt from draw.io cells and self-designed SVG glyphs.",
        "Draw.io trace role: recreate modules, arrows, text, and SVG glyph placement on a 1800 x 600 canvas.",
        "Aspect ratio: 3:1.",
        "",
        "## Topology",
        "",
        "1. Target protein/DNA inputs define target chains.",
        "2. LigandMPNN generates or redesigns binder sequences after cycle 0.",
        "3. Protenix runs GPU inference and predicts binder-target structure plus confidence.",
        "4. Confidence filtering keeps designs with high ipTM/pLDDT and low alanine bias.",
        "5. High-confidence YAML, CIF, and summary JSON are saved.",
        "6. Optional AlphaFold3 validation checks selected hits.",
        "7. A feedback route returns filtered structural results to LigandMPNN redesign.",
        "",
        "## Layout Blueprint",
        "",
        "Canvas: 1800 x 600 px, 20 px grid.",
        "Main lane: five left-to-right modules at y=74 with aligned headers and direct horizontal arrows.",
        "Feedback corridor: y=525, below the main modules, clear of text and glyph bodies.",
        "Optional validation branch: lower-right module at y=415, dashed routes from filtering to AF3 and then to output.",
        "",
        "## Complex SVG Glyph Decisions",
        "",
        "| Concept | SVG source mode | Editable SVG | Draw.io bbox |",
        "|---|---|---|---|",
    ]
    for name, bbox in GLYPH_BBOXES.items():
        lines.append(f"| {name} | self-designed | assets/svg/{name}.svg | {bbox} |")
    lines.extend(
        [
            "",
            "Why SVG was used: protein ribbons, DNA helix, GPU/model inference, structure complex, confidence panel, output files, and AF3 validation are silhouette-sensitive or would need too many draw.io primitives to remain clean.",
            "Duplicate primitive removal: no separate primitive copy is drawn for any inserted SVG concept; labels remain editable draw.io text outside glyph bodies.",
            "",
            "## Intended Text Inventory",
            "",
            "- 1. Target inputs",
            "- Protein target",
            "- DNA or nucleic-acid target",
            "- 2. Binder redesign",
            "- LigandMPNN",
            "- A C D E F G H I K L ...",
            "- Binder sequences",
            "- 3. Structure and confidence",
            "- Protenix",
            "- Model inference (GPU)",
            "- Predicted binder-target complex",
            "- High",
            "- Low",
            "- 4. Confidence filtering",
            "- ipTM >= 0.80",
            "- pLDDT >= 0.80",
            "- alanine <= 0.20",
            "- 5. Output",
            "- YAML",
            "- CIF",
            "- JSON",
            "- high ipTM / pLDDT hits",
            "- 6. Optional validation",
            "- AlphaFold3 validation",
            "- Iterative redesign loop",
            "- optional",
            "",
            "## Trace Mapping",
            "",
            "| Reference region | Draw.io module | Draw.io bbox | Labels |",
            "|---|---|---|---|",
        ]
    )
    for region in REGIONS:
        lines.append(f"| {region['name']} | {region['name']} | {region['bbox']} | see text inventory |")
    lines.extend(
        [
            "",
            "## QA Log",
            "",
            "Generated by build_protenix_pipeline.py. Run qa_drawio.py, export_drawio_preview.py, and compare_drawio_reference.py after generation; append final metrics below.",
        ]
    )
    NOTES_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build(reference: Path | None) -> None:
    ensure_dirs()
    write_svgs()
    copy_reference(reference)
    svg_paths = {name: ASSET_DIR / f"{name}.svg" for name in SVG_BUILDERS}
    build_drawio(svg_paths)
    crop_reference()
    write_regions()
    write_notes()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--imagegen-reference", type=Path)
    parser.add_argument("--crop-rendered", type=Path)
    args = parser.parse_args()
    if args.crop_rendered:
        ensure_dirs()
        crop_rendered(args.crop_rendered)
        return
    build(args.imagegen_reference)


if __name__ == "__main__":
    main()
