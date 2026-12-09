"""Build the offline gallery from the asset manifest using the standard library."""

import argparse
from html import escape
import json
from pathlib import Path
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "status": ("Room status", (16, 24, 48)),
    "expression": ("Expression", (24, 32, 64)),
    "identity": ("Identity", (24, 32, 64)),
}
SVG_NAMESPACE = "{http://www.w3.org/2000/svg}"
SVG_ELEMENTS = {
    "svg", "title", "defs", "linearGradient", "radialGradient", "stop",
    "g", "path", "rect", "ellipse", "circle",
}


def load_icons():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    icons = manifest["icons"]
    files = set()
    for icon in icons:
        slug = icon["id"]
        path = f"icons/{slug}.svg"
        if (
            not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
            or icon["file"] != path
            or icon["group"] not in GROUPS
            or not icon["label"].strip()
            or path in files
        ):
            raise ValueError(f"Invalid icon entry {icon}")

        source = (ROOT / path).read_text(encoding="utf-8")
        svg = ElementTree.fromstring(source)
        view_box = f"0 0 {manifest['canvas']} {manifest['canvas']}"
        if svg.tag != f"{SVG_NAMESPACE}svg" or svg.get("viewBox") != view_box:
            raise ValueError(f"{path} must use viewBox \"{view_box}\"")

        for element in svg.iter():
            if element.tag.removeprefix(SVG_NAMESPACE) not in SVG_ELEMENTS:
                raise ValueError(f"Unexpected SVG element in {path}: {element.tag}")
            if any(key.startswith("on") or key.endswith("href") for key in element.attrib):
                raise ValueError(f"Unexpected SVG reference or event handler in {path}")
        ids = {element.get("id") for element in svg.iter()}
        for reference in re.findall(r"url\(([^)]+)\)", source):
            if not reference.startswith("#") or reference[1:] not in ids:
                raise ValueError(f"Unresolved paint reference in {path}: {reference}")
        files.add(path)

    if files != {str(path.relative_to(ROOT)) for path in (ROOT / "icons").glob("*.svg")}:
        raise ValueError("The manifest must include every SVG in icons/")
    return icons


def svg_img(path, size):
    return f'<img src="{path}" width="{size}" height="{size}" alt="">'


def card(icon, sizes):
    path = escape(icon["file"])
    label = escape(icon["label"])
    samples = " ".join(svg_img(path, size) for size in sizes)
    lines = [
        "        <article>",
        f'          <a href="{path}" target="_blank" rel="noopener">',
        f"            {svg_img(path, 128)}",
        f"            <h3>{label}</h3>",
        "          </a>",
    ]
    if icon.get("description"):
        lines.append(f'          <p class="description">{escape(icon["description"])}</p>')
    lines.extend([
        '          <div class="sizes" aria-hidden="true">',
        f"            <div>{samples}</div>",
        f'            <div class="dark">{samples}</div>',
        "          </div>",
        "        </article>",
    ])
    return "\n".join(lines)


def section(group, title, sizes, icons):
    rows = "\n".join(card(icon, sizes) for icon in icons if icon["group"] == group)
    return "\n".join([
        f'    <section id="{group}" aria-labelledby="{group}-title">',
        f'      <h2 id="{group}-title">{title}</h2>',
        f'      <p class="size-note">{sizes[0]}, {sizes[1]} and {sizes[2]} px on light and dark backgrounds.</p>',
        '      <div class="icons">',
        rows,
        "      </div>",
        "    </section>",
    ])


def options(icons, selected):
    return "\n".join(
        f'            <option value="{escape(icon["file"])}"'
        f'{" selected" if icon["id"] == selected else ""}>{escape(icon["label"])}</option>'
        for icon in icons
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the committed gallery")
    args = parser.parse_args()
    icons = load_icons()
    gallery = (ROOT / "tools/gallery.html").read_text(encoding="utf-8")
    gallery = gallery.replace("<!--ICON_COUNT-->", str(len(icons)))
    gallery = gallery.replace("<!--ICON_SECTIONS-->", "\n".join(
        section(group, title, sizes, icons) for group, (title, sizes) in GROUPS.items()
    ))
    gallery = gallery.replace("<!--STATUS_OPTIONS-->", options(
        (icon for icon in icons if icon.get("selection") == "manual"), "available"
    ))
    gallery = gallery.replace("<!--SIGNAL_OPTIONS-->", options(
        (icon for icon in icons if icon["group"] == "expression"), "text-works-better"
    ))
    output = ROOT / "index.html"
    if args.check:
        if not output.exists() or output.read_text(encoding="utf-8") != gallery:
            raise SystemExit("index.html is stale. Run python3 tools/build_gallery.py")
    else:
        output.write_text(gallery, encoding="utf-8")
    print(f"Validated {len(icons)} standalone SVGs and the offline gallery.")


if __name__ == "__main__":
    main()
