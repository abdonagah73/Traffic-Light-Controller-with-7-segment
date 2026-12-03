"""Automated verification suite for Traffic_Light_Controller_with_7_Segment_Report.pptx."""

from pathlib import Path
import re
import sys
import zipfile
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
PPTX_PATH = ROOT / "Traffic_Light_Controller_with_7_Segment_Report.pptx"

EXPECTED_W_EMU = 6858000  # 7.5 in
EXPECTED_H_EMU = 9906000  # 10.833 in
EXPECTED_SLIDES = 12


def collect_slide_text(slide) -> str:
    """Gather all text from shapes, grouped shapes, and tables on a slide."""
    chunks: list[str] = []

    def walk_shape(shp) -> None:
        if shp.has_text_frame:
            chunks.append(shp.text_frame.text)
        if shp.has_table:
            for row in shp.table.rows:
                for cell in row.cells:
                    chunks.append(cell.text)
        if shp.shape_type == MSO_SHAPE_TYPE.GROUP:
            for child in shp.shapes:
                walk_shape(child)

    for shape in slide.shapes:
        walk_shape(shape)
    return "\n".join(chunks)


def verify_assets() -> None:
    required = [
        "bg_frame.jpeg",
        "hnu_logo.png",
        "sch_full.png",
        "sch_555.png",
        "sch_4017_leds.png",
        "sch_74192_7447.png",
    ]
    for name in required:
        p = ASSETS_DIR / name
        assert p.exists(), f"Missing asset: {p}"
        with Image.open(p) as im:
            w, h = im.size
            assert w > 100 and h > 100, f"Asset too small: {name} ({w}x{h})"


def verify_pptx_xml_integrity(path: Path) -> None:
    assert path.exists(), f"Output PPTX missing: {path}"
    with zipfile.ZipFile(path, "r") as zf:
        for member in zf.namelist():
            if member.endswith(".xml") or member.endswith(".rels"):
                data = zf.read(member)
                etree.fromstring(data)


def verify_presentation() -> None:
    prs = Presentation(str(PPTX_PATH))
    assert prs.slide_width == EXPECTED_W_EMU, f"Width {prs.slide_width} != {EXPECTED_W_EMU}"
    assert prs.slide_height == EXPECTED_H_EMU, f"Height {prs.slide_height} != {EXPECTED_H_EMU}"
    assert len(prs.slides) == EXPECTED_SLIDES, f"Slide count {len(prs.slides)} != {EXPECTED_SLIDES}"

    # Slide 1 (Cover) checks
    cover = prs.slides[0]
    cover_text = collect_slide_text(cover)
    cover_lower = cover_text.lower()
    assert "electrical engineering" in cover_lower, "Missing course name 'Electrical Engineering' on cover"
    assert "traffic light controller" in cover_lower, "Missing project title on cover"
    assert "7-segment" in cover_lower or "7 segment" in cover_lower, "Missing 7-Segment on cover"
    assert "dr." in cover_lower, "Missing doctor placeholder 'Dr.' on cover"

    tables = [s.table for s in cover.shapes if s.has_table]
    assert tables, "Cover must contain an editable table for the 5 students"
    team_tbl = tables[0]
    assert len(team_tbl.rows) >= 6, f"Team table must have header + 5 students (>=6 rows), got {len(team_tbl.rows)}"
    assert len(team_tbl.columns) >= 3, f"Team table must have >=3 columns (No, Name, Code), got {len(team_tbl.columns)}"

    cover_pics = [s for s in cover.shapes if s.shape_type == MSO_SHAPE_TYPE.PICTURE]
    assert len(cover_pics) >= 2, f"Cover must have >=2 images (bg_frame + hnu_logo), got {len(cover_pics)}"

    # Cross-slide checks
    all_texts: list[str] = []
    for idx, slide in enumerate(prs.slides, start=1):
        txt = collect_slide_text(slide)
        assert txt.strip(), f"Slide {idx} has no text"
        all_texts.append(txt)

        pics = [s for s in slide.shapes if s.shape_type == MSO_SHAPE_TYPE.PICTURE]
        assert pics, f"Slide {idx} is missing background image"

        # Verify no non-background shape exceeds slide bounds (tiny 2000 EMU rounding slack)
        for shp in slide.shapes:
            if shp.shape_type == MSO_SHAPE_TYPE.PICTURE and shp.left == 0 and shp.top == 0:
                continue
            assert shp.left >= -2000, f"Slide {idx} shape {shp.name} left < 0 ({shp.left})"
            assert shp.top >= -2000, f"Slide {idx} shape {shp.name} top < 0 ({shp.top})"
            assert shp.left + shp.width <= EXPECTED_W_EMU + 5000, (
                f"Slide {idx} shape {shp.name} overflows right edge"
            )
            assert shp.top + shp.height <= EXPECTED_H_EMU + 5000, (
                f"Slide {idx} shape {shp.name} overflows bottom edge"
            )

    full_text = "\n".join(all_texts)
    full_lower = full_text.lower()

    required_tokens = [
        "NE555",
        "CD4017",
        "74192",
        "7447",
        "1N4148",
        "220",
        "100",
        "0100",
        "TCD",
        "PL",
        "Common-Anode",
    ]
    for tok in required_tokens:
        assert tok.lower() in full_lower, f"Missing required circuit token: {tok}"

    forbidden_patterns = [
        r"\bmobile internet\b",
        r"\bmohamed ashraf\b",
        r"\bgprs\b",
        r"\blte\b",
        r"\bfiber optic\b",
        r"\b9 to 0\b",
        r"9 → 8",
        r"\b9 through 3\b",
    ]
    for pat in forbidden_patterns:
        assert not re.search(pat, full_lower), f"Stale/incorrect token matched: {pat}"


def main() -> None:
    verify_assets()
    verify_pptx_xml_integrity(PPTX_PATH)
    verify_presentation()
    print("ALL VERIFICATION CHECKS PASSED (12 slides, A4 Portrait, verified Proteus specs).")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
