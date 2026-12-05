"""Validate animated and reduced-motion SVGs before publishing."""
from pathlib import Path
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
for variant in ("light", "dark", "light-static", "dark-static"):
    path = Path(f"profile-3d-contrib/profile-blue-{variant}.svg")
    text = path.read_text()
    root = ET.fromstring(text)
    assert root.tag == SVG + "svg", path
    assert root.findall(f".//{SVG}text"), f"Missing chart labels: {path}"
    assert "contributions" in text, f"Missing contribution total: {path}"
    animations = root.findall(f".//{SVG}animateTransform")
    if variant.endswith("-static"):
        assert not animations and not root.findall(f".//{SVG}animate"), path
    else:
        assert animations, f"Missing SVG growth animation: {path}"
    print(f"Validated {path} ({path.stat().st_size:,} bytes)")
