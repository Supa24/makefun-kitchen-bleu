import os
from pathlib import Path

TEXT = (
    "Blue Kitchen, 10g oils: lemon 1.8g, grapefruit 1.6g, mint 0.6g, "
    "ginger 1.0g, cedarwood 2.2g, sandalwood 1.8g, incense 1.0g "
    "(=10.0g), plus 40g perfumer's alcohol. In a dark glass bottle, add "
    "cedarwood, sandalwood and incense first, then ginger, then grapefruit, "
    "lemon and mint last. Pour in the alcohol, cap and shake 30 seconds. "
    "Macerate 14 days in a cool dark cupboard, shaking gently daily for the "
    "first week, then rest 2 days before bottling. Patch test: dab a drop "
    "on your inner elbow, wait 24 hours, and skip it if it itches or "
    "reddens; keep citrus skin out of strong sun."
)

os.makedirs("/output", exist_ok=True)
Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
