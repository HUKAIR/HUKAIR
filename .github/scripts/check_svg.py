"""Validate generated SVGs before publishing and honor reduced-motion preferences."""
from pathlib import Path
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
for theme in ("light", "dark"):
    path = Path(f"profile-3d-contrib/profile-blue-{theme}.svg")
    text = path.read_text()
    root = ET.fromstring(text)
    assert root.tag == SVG + "svg", path
    assert root.findall(f".//{SVG}text"), f"Missing chart labels: {path}"
    assert "contributions" in text, f"Missing contribution total: {path}"
    assert "@keyframes" in text, f"Missing growth animation: {path}"
    # All animation uses CSS; the static final geometry remains when it is disabled.
    rule = "<style>@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
    if rule not in text:
        text = text.replace("</svg>", rule + "</svg>")
        ET.fromstring(text)
        path.write_text(text)
    print(f"Validated {path} ({path.stat().st_size:,} bytes)")
