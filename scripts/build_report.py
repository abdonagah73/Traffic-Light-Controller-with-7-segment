"""Build Traffic_Light_Controller_with_7_Segment_Report.pptx (12-slide A4 Portrait)."""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT_PPTX = ROOT / "Traffic_Light_Controller_with_7_Segment_Report.pptx"

SLIDE_W_EMU = 6858000  # 7.5 in
SLIDE_H_EMU = 9906000  # 10.833 in

# Safe area inside the hexagonal frame (white inner box is 0.75..6.74 x 0.77..10.04)
LEFT = 0.92
CONTENT_W = 5.66
TOP = 0.94
FOOTER_Y = 9.52
TOTAL_SLIDES = 12

# Palette matching reference template + clean traffic-light functional accents
NAVY = RGBColor(0x00, 0x37, 0x57)
CYAN = RGBColor(0x45, 0xB0, 0xE1)
DARK = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x47, 0x55, 0x69)
LIGHT_MUTED = RGBColor(0x64, 0x74, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD_BG = RGBColor(0xF1, 0xF6, 0xFA)
ALT_ROW = RGBColor(0xF8, 0xFA, 0xFC)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)

RED_FG = RGBColor(0xB9, 0x1C, 0x1C)
RED_BG = RGBColor(0xFE, 0xF2, 0xF2)
RED_BD = RGBColor(0xFC, 0xA5, 0xA5)

GREEN_FG = RGBColor(0x15, 0x80, 0x3D)
GREEN_BG = RGBColor(0xF0, 0xFD, 0xF4)
GREEN_BD = RGBColor(0x86, 0xEF, 0xAC)

AMBER_FG = RGBColor(0xB4, 0x53, 0x09)
AMBER_BG = RGBColor(0xFF, 0xFB, 0xEB)
AMBER_BD = RGBColor(0xFC, 0xD3, 0x4D)

FONT_HEAD = "Copperplate Gothic Bold"
FONT_BODY = "Arial"


def add_base_slide(prs: Presentation, page_num: int | None = None):
    """Create a blank A4 slide with the hexagonal frame background and optional footer."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.shapes.add_picture(
        str(ASSETS / "bg_frame.jpeg"),
        Emu(0),
        Emu(0),
        width=Emu(SLIDE_W_EMU),
        height=Emu(SLIDE_H_EMU),
    )
    if page_num is not None:
        tb = slide.shapes.add_textbox(
            Inches(LEFT), Inches(FOOTER_Y), Inches(CONTENT_W - 1.10), Inches(0.28)
        )
        tf = tb.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = "Electrical Engineering  \u2022  Traffic Light Controller with 7-Segment (4 \u2192 0)"
        r.font.name = FONT_BODY
        r.font.size = Pt(8.5)
        r.font.color.rgb = LIGHT_MUTED

        pn = slide.shapes.add_textbox(
            Inches(LEFT + CONTENT_W - 1.05), Inches(FOOTER_Y), Inches(1.05), Inches(0.28)
        )
        ptf = pn.text_frame
        ptf.margin_left = ptf.margin_right = ptf.margin_top = ptf.margin_bottom = 0
        pp = ptf.paragraphs[0]
        pp.alignment = PP_ALIGN.RIGHT
        pr = pp.add_run()
        pr.text = f"Page {page_num} / {TOTAL_SLIDES}"
        pr.font.name = FONT_BODY
        pr.font.size = Pt(8.5)
        pr.font.bold = True
        pr.font.color.rgb = NAVY
    return slide


def add_section_header(slide, badge_num: str, title: str, subtitle: str) -> float:
    """Add consistent numbered section badge + title + concise subtitle. Returns next Y."""
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(LEFT), Inches(TOP), Inches(0.46), Inches(0.42)
    )
    badge.adjustments[0] = 0.22
    badge.fill.solid()
    badge.fill.fore_color.rgb = NAVY
    badge.line.fill.background()
    btf = badge.text_frame
    btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp = btf.paragraphs[0]
    bp.alignment = PP_ALIGN.CENTER
    br = bp.add_run()
    br.text = badge_num
    br.font.name = FONT_BODY
    br.font.size = Pt(13)
    br.font.bold = True
    br.font.color.rgb = WHITE

    tb = slide.shapes.add_textbox(
        Inches(LEFT + 0.56), Inches(TOP - 0.02), Inches(CONTENT_W - 0.56), Inches(0.46)
    )
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.name = FONT_HEAD
    r.font.size = Pt(15.5)
    r.font.bold = True
    r.font.color.rgb = NAVY

    sub = slide.shapes.add_textbox(
        Inches(LEFT), Inches(TOP + 0.46), Inches(CONTENT_W), Inches(0.28)
    )
    stf = sub.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sr = sp.add_run()
    sr.text = subtitle
    sr.font.name = FONT_BODY
    sr.font.size = Pt(9.5)
    sr.font.color.rgb = MUTED

    return TOP + 0.80


def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_rgb: RGBColor = CARD_BG,
    border_rgb: RGBColor = BORDER,
    border_pt: float = 1.0,
    radius: float = 0.06,
):
    """Add a clean rounded card container with subtle border."""
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    shp.line.color.rgb = border_rgb
    shp.line.width = Pt(border_pt)
    return shp


def add_rich_text(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    lines: list[dict],
    margin: float = 0.10,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    """Add a formatted multi-paragraph text box."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin * 0.75)
    tf.margin_bottom = Inches(margin * 0.75)

    for idx, item in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = item.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(item.get("space_after", 4))
        p.line_spacing = item.get("line_spacing", 1.15)
        runs = item.get("runs")
        if runs:
            for rspec in runs:
                r = p.add_run()
                r.text = rspec["text"]
                r.font.name = rspec.get("font", FONT_BODY)
                r.font.size = Pt(rspec.get("size", 10.5))
                r.font.bold = rspec.get("bold", False)
                r.font.italic = rspec.get("italic", False)
                r.font.color.rgb = rspec.get("color", DARK)
        else:
            r = p.add_run()
            r.text = item["text"]
            r.font.name = item.get("font", FONT_BODY)
            r.font.size = Pt(item.get("size", 10.5))
            r.font.bold = item.get("bold", False)
            r.font.italic = item.get("italic", False)
            r.font.color.rgb = item.get("color", DARK)
    return tb


def set_cell_border(cell, color_hex: str = "CBD5E1", width_emu: int = 9525) -> None:
    """Set thin clean grid borders on a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(tag, {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}):
            tcPr.remove(old)
        ln = parse_xml(
            f'<{tag} {nsdecls("a")} w="{width_emu}" cap="flat" cmpd="sng" algn="ctr">'
            f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill>'
            f'<a:prstDash val="solid"/>'
            f"</{tag}>"
        )
        tcPr.append(ln)


def style_table_cell(
    cell,
    text: str,
    fill_rgb: RGBColor,
    text_rgb: RGBColor = DARK,
    font_size: float = 9.5,
    bold: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    pad_lr: float = 0.08,
    pad_tb: float = 0.04,
) -> None:
    """Format a single table cell consistently."""
    cell.fill.solid()
    cell.fill.fore_color.rgb = fill_rgb
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(pad_lr)
    cell.margin_right = Inches(pad_lr)
    cell.margin_top = Inches(pad_tb)
    cell.margin_bottom = Inches(pad_tb)
    set_cell_border(cell)

    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT_BODY
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = text_rgb


def add_fitted_image_card(
    slide,
    img_path: Path,
    x: float,
    y: float,
    w: float,
    h: float,
    caption: str,
) -> float:
    """Place an image inside a clean bordered white card without distorting its aspect ratio."""
    add_card(slide, x, y, w, h, fill_rgb=WHITE, border_rgb=BORDER, border_pt=1.0, radius=0.03)
    cap_h = 0.28
    pad = 0.08
    avail_w = w - 2 * pad
    avail_h = h - cap_h - 2 * pad

    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(avail_w / iw, avail_h / ih)
    draw_w = iw * ratio
    draw_h = ih * ratio
    ix = x + (w - draw_w) / 2.0
    iy = y + pad + (avail_h - draw_h) / 2.0
    slide.shapes.add_picture(str(img_path), Inches(ix), Inches(iy), Inches(draw_w), Inches(draw_h))

    add_rich_text(
        slide,
        x + 0.08,
        y + h - cap_h,
        w - 0.16,
        cap_h - 0.02,
        [{"text": caption, "size": 8.5, "italic": True, "color": MUTED, "align": PP_ALIGN.CENTER}],
        margin=0.02,
        valign=MSO_ANCHOR.MIDDLE,
    )
    return y + h


def add_arrow_down(slide, cx: float, y1: float, y2: float, color: RGBColor = CYAN) -> None:
    """Draw a small crisp downward arrow connector."""
    h = max(0.14, y2 - y1)
    arr = slide.shapes.add_shape(
        MSO_SHAPE.DOWN_ARROW, Inches(cx - 0.11), Inches(y1), Inches(0.22), Inches(h)
    )
    arr.fill.solid()
    arr.fill.fore_color.rgb = color
    arr.line.fill.background()


# ---------------------------------------------------------------------------
# Slide Builders (1 .. 12)
# ---------------------------------------------------------------------------


def build_slide_01_cover(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=None)

    # University Logo
    logo_size = 1.95
    slide.shapes.add_picture(
        str(ASSETS / "hnu_logo.png"),
        Inches(LEFT + (CONTENT_W - logo_size) / 2.0),
        Inches(0.98),
        Inches(logo_size),
        Inches(logo_size),
    )

    # Course Pill
    pill = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(LEFT + 1.18), Inches(3.08), Inches(3.30), Inches(0.36)
    )
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = NAVY
    pill.line.fill.background()
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pr = pp.add_run()
    pr.text = "ELECTRICAL ENGINEERING"
    pr.font.name = FONT_HEAD
    pr.font.size = Pt(11.5)
    pr.font.bold = True
    pr.font.color.rgb = WHITE

    # Project Title & Subtitle
    add_rich_text(
        slide,
        LEFT,
        3.56,
        CONTENT_W,
        1.24,
        [
            {
                "text": "TRAFFIC LIGHT CONTROLLER\nWITH 7-SEGMENT COUNTDOWN",
                "font": FONT_HEAD,
                "size": 17.5,
                "bold": True,
                "color": NAVY,
                "align": PP_ALIGN.CENTER,
                "space_after": 6,
                "line_spacing": 1.15,
            },
            {
                "text": "Digital Logic & Proteus Simulation Report  \u2022  NE555, CD4017, 74192 & 7447 (4 \u2192 0)",
                "size": 10.0,
                "color": MUTED,
                "align": PP_ALIGN.CENTER,
                "space_after": 0,
            },
        ],
        margin=0.04,
    )

    # Team Section Label
    add_rich_text(
        slide,
        LEFT,
        4.92,
        CONTENT_W,
        0.26,
        [
            {
                "text": "PREPARED BY (PROJECT TEAM \u2014 5 STUDENTS)",
                "font": FONT_HEAD,
                "size": 10.5,
                "bold": True,
                "color": NAVY,
                "align": PP_ALIGN.CENTER,
            }
        ],
        margin=0.0,
    )

    # Editable 6x3 Table for 5 Students + IDs/Codes
    tbl_shape = slide.shapes.add_table(6, 3, Inches(LEFT), Inches(5.22), Inches(CONTENT_W), Inches(2.46))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.56)
    tbl.columns[1].width = Inches(3.30)
    tbl.columns[2].width = Inches(1.80)

    headers = ["No.", "Student Name", "Student Code / ID"]
    for c_idx, h_text in enumerate(headers):
        style_table_cell(
            tbl.cell(0, c_idx),
            h_text,
            fill_rgb=NAVY,
            text_rgb=WHITE,
            font_size=10.0,
            bold=True,
            align=PP_ALIGN.CENTER if c_idx != 1 else PP_ALIGN.LEFT,
        )

    for i in range(1, 6):
        row_bg = WHITE if i % 2 == 1 else ALT_ROW
        style_table_cell(tbl.cell(i, 0), str(i), fill_rgb=row_bg, text_rgb=NAVY, font_size=10.0, bold=True, align=PP_ALIGN.CENTER)
        style_table_cell(tbl.cell(i, 1), f"[Student {i} Name]", fill_rgb=row_bg, text_rgb=DARK, font_size=10.0, bold=False, align=PP_ALIGN.LEFT)
        style_table_cell(tbl.cell(i, 2), f"[Code / ID {i}]", fill_rgb=row_bg, text_rgb=MUTED, font_size=10.0, bold=False, align=PP_ALIGN.CENTER)

    # Supervisor & Academic Info Card
    add_card(slide, LEFT, 7.88, CONTENT_W, 1.56, fill_rgb=CARD_BG, border_rgb=CYAN, border_pt=1.2)
    add_rich_text(
        slide,
        LEFT + 0.10,
        7.98,
        CONTENT_W - 0.20,
        1.36,
        [
            {
                "runs": [
                    {"text": "Supervised by:  ", "size": 11.5, "bold": True, "color": MUTED},
                    {"text": "Dr. [Doctor Name]", "size": 12.5, "bold": True, "color": NAVY},
                ],
                "align": PP_ALIGN.CENTER,
                "space_after": 8,
            },
            {
                "runs": [
                    {"text": "Course: ", "size": 10.5, "bold": True, "color": NAVY},
                    {"text": "Electrical Engineering     |     ", "size": 10.5, "color": DARK},
                    {"text": "Group: ", "size": 10.5, "bold": True, "color": NAVY},
                    {"text": "[Group]", "size": 10.5, "color": DARK},
                ],
                "align": PP_ALIGN.CENTER,
                "space_after": 6,
            },
            {
                "text": "Helwan National University (HNU)   \u2022   Academic Year: 2026 / 2027",
                "size": 9.5,
                "color": MUTED,
                "align": PP_ALIGN.CENTER,
                "space_after": 0,
            },
        ],
        margin=0.04,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_slide_02_abstract_objectives(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=2)
    y = add_section_header(
        slide,
        "01",
        "ABSTRACT & PROJECT OBJECTIVES",
        "System summary and core digital engineering learning outcomes",
    )

    # Abstract card
    add_card(slide, LEFT, y, CONTENT_W, 2.32, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.04,
        CONTENT_W - 0.12,
        2.24,
        [
            {"text": "ABSTRACT", "font": FONT_HEAD, "size": 11.5, "bold": True, "color": NAVY, "space_after": 5},
            {
                "text": (
                    "This report presents the design, simulation, and hardware architecture of a Traffic Light "
                    "Controller with a 7-Segment Countdown Display built entirely from discrete digital ICs "
                    "without a microcontroller. An NE555 timer configured in astable mode generates a shared "
                    "~1.20 Hz clock signal (T \u2248 0.832 s) powered by a regulated +5V DC supply."
                ),
                "size": 10.0,
                "color": DARK,
                "space_after": 6,
            },
            {
                "text": (
                    "A CD4017 decade counter drives Red (Q0\u2013Q3), Green (Q4\u2013Q7), and Yellow (Q8\u2013Q9) LEDs "
                    "through a 10-diode (1N4148) OR matrix. In parallel, a 74192 presettable BCD down counter "
                    "preset to 0100\u2082 (4) counts from 4 down to 0 and auto-reloads via TCD \u2192 PL, driving "
                    "a Common-Anode 7-segment display through a 7447 BCD-to-7-segment decoder."
                ),
                "size": 10.0,
                "color": DARK,
                "space_after": 0,
            },
        ],
        margin=0.10,
    )

    y += 2.50
    add_rich_text(
        slide,
        LEFT,
        y,
        CONTENT_W,
        0.28,
        [{"text": "KEY PROJECT OBJECTIVES", "font": FONT_HEAD, "size": 11.5, "bold": True, "color": NAVY}],
        margin=0.0,
    )
    y += 0.34

    objectives = [
        ("01", "Astable Clock Generation", "Configure NE555 with R5 = 10 k\u03a9, R4 = 1 k\u03a9, and C4 = 100 \u00b5F to produce stable clock pulses."),
        ("02", "Sequential Phase Control", "Use CD4017 decoded outputs Q0\u2013Q9 to step through Red, Green, and Yellow traffic states."),
        ("03", "Diode-OR Steering Matrix", "Combine multiple CD4017 outputs safely using 1N4148 diodes without back-feeding pins."),
        ("04", "4 \u2192 0 Countdown Logic", "Preset 74192 to binary 0100\u2082 (4) and loop TCD to PL for automatic reload after zero."),
        ("05", "7-Segment Decoding", "Interface 7447 active-low outputs with a Common-Anode display via 220 \u03a9 resistors."),
        ("06", "Proteus Verification", "Simulate the full +5V circuit in Proteus and validate transitions before breadboarding."),
    ]

    col_w = (CONTENT_W - 0.20) / 2.0
    card_h = 1.46
    gap_x = 0.20
    gap_y = 0.16

    for idx, (num, heading, desc) in enumerate(objectives):
        row = idx // 2
        col = idx % 2
        cx = LEFT + col * (col_w + gap_x)
        cy = y + row * (card_h + gap_y)
        add_card(slide, cx, cy, col_w, card_h, fill_rgb=WHITE, border_rgb=BORDER)

        # Mini pill number
        num_pill = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx + 0.12), Inches(cy + 0.12), Inches(0.38), Inches(0.28)
        )
        num_pill.adjustments[0] = 0.3
        num_pill.fill.solid()
        num_pill.fill.fore_color.rgb = CYAN
        num_pill.line.fill.background()
        ntf = num_pill.text_frame
        ntf.margin_left = ntf.margin_right = ntf.margin_top = ntf.margin_bottom = 0
        ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
        np = ntf.paragraphs[0]
        np.alignment = PP_ALIGN.CENTER
        nr = np.add_run()
        nr.text = num
        nr.font.name = FONT_BODY
        nr.font.size = Pt(9.5)
        nr.font.bold = True
        nr.font.color.rgb = WHITE

        add_rich_text(
            slide,
            cx + 0.08,
            cy + 0.44,
            col_w - 0.16,
            card_h - 0.50,
            [
                {"text": heading, "size": 10.5, "bold": True, "color": NAVY, "space_after": 3},
                {"text": desc, "size": 9.3, "color": DARK, "space_after": 0, "line_spacing": 1.12},
            ],
            margin=0.06,
        )


def build_slide_03_intro_architecture(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=3)
    y = add_section_header(
        slide,
        "02",
        "INTRODUCTION & ARCHITECTURE",
        "Dual-path digital architecture synchronizing signal phases and countdown display",
    )

    add_card(slide, LEFT, y, CONTENT_W, 1.62, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.04,
        CONTENT_W - 0.12,
        1.54,
        [
            {
                "text": (
                    "Traffic signal controllers regulate intersection flow using deterministic timing intervals. "
                    "In digital electronics, building a traffic light with discrete timer and counter ICs "
                    "demonstrates sequential logic, clock division, diode steering, and BCD decoding without "
                    "a microcontroller."
                ),
                "size": 9.8,
                "color": DARK,
                "space_after": 6,
            },
            {
                "text": (
                    "This design splits into two parallel branches driven by one NE555 clock bus: a 10-state "
                    "LED sequencer (CD4017 + 1N4148 diodes) and a modulo-5 countdown (74192 + 7447 + "
                    "Common-Anode 7-Segment) cycling repeatedly from 4 down to 0."
                ),
                "size": 9.8,
                "color": DARK,
                "space_after": 0,
            },
        ],
        margin=0.10,
    )

    y += 1.74
    add_rich_text(
        slide,
        LEFT,
        y,
        CONTENT_W,
        0.24,
        [{"text": "SYSTEM BLOCK DIAGRAM", "font": FONT_HEAD, "size": 11.5, "bold": True, "color": NAVY}],
        margin=0.0,
    )
    y += 0.28

    # Diagram Container
    diag_h = 4.76
    add_card(slide, LEFT, y, CONTENT_W, diag_h, fill_rgb=WHITE, border_rgb=BORDER)

    def draw_block(bx: float, by: float, bw: float, bh: float, title: str, sub: str, bg: RGBColor, fg: RGBColor, bd: RGBColor):
        add_card(slide, bx, by, bw, bh, fill_rgb=bg, border_rgb=bd, border_pt=1.2, radius=0.08)
        add_rich_text(
            slide,
            bx + 0.05,
            by + 0.04,
            bw - 0.10,
            bh - 0.08,
            [
                {"text": title, "size": 10.0, "bold": True, "color": fg, "align": PP_ALIGN.CENTER, "space_after": 2},
                {"text": sub, "size": 8.8, "color": DARK, "align": PP_ALIGN.CENTER, "space_after": 0},
            ],
            margin=0.03,
            valign=MSO_ANCHOR.MIDDLE,
        )

    cx = LEFT + CONTENT_W / 2.0
    # Top Power + Clock blocks
    draw_block(cx - 2.15, y + 0.14, 4.30, 0.64, "+5V DC Regulated Power Supply", "Decoupling Capacitors C1 = 100 nF, C2 = 100 nF", CARD_BG, NAVY, CYAN)
    add_arrow_down(slide, cx, y + 0.81, y + 1.01)
    draw_block(cx - 2.15, y + 1.04, 4.30, 0.70, "U2: NE555 Astable Clock Generator", "R5 = 10 k\u03a9, R4 = 1 k\u03a9, C4 = 100 \u00b5F  |  T \u2248 0.832 s  |  SPST Switch", NAVY, WHITE, NAVY)
    slide.shapes[-2].fill.fore_color.rgb = NAVY
    for p in slide.shapes[-1].text_frame.paragraphs:
        for r in p.runs:
            r.font.color.rgb = WHITE

    # Horizontal distribution bar using thin rectangle
    branch_y = y + 1.88
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx - 1.42), Inches(branch_y), Inches(2.84), Inches(0.04))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CYAN
    bar.line.fill.background()
    stem = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx - 0.02), Inches(y + 1.74), Inches(0.04), Inches(0.16))
    stem.fill.solid()
    stem.fill.fore_color.rgb = CYAN
    stem.line.fill.background()

    lx = LEFT + 0.22
    rx = LEFT + CONTENT_W - 2.58
    bw = 2.36
    l_cx = lx + bw / 2.0
    r_cx = rx + bw / 2.0

    add_arrow_down(slide, l_cx, branch_y + 0.05, branch_y + 0.25)
    add_arrow_down(slide, r_cx, branch_y + 0.05, branch_y + 0.25)

    # Left Branch: Traffic Lights
    draw_block(lx, y + 2.16, bw, 0.70, "U1: CD4017 Counter", "10 Decoded Outputs (Q0\u2013Q9)\nPin 13 (E) & Pin 15 (MR) \u2192 GND", CARD_BG, NAVY, CYAN)
    add_arrow_down(slide, l_cx, y + 2.89, y + 3.09)
    draw_block(lx, y + 3.12, bw, 0.66, "10\u00d7 1N4148 Diode-OR", "Q0\u2013Q3 \u2192 Red  |  Q4\u2013Q7 \u2192 Green\nQ8\u2013Q9 \u2192 Yellow", ALT_ROW, NAVY, BORDER)
    add_arrow_down(slide, l_cx, y + 3.81, y + 4.01)
    draw_block(lx, y + 4.04, bw, 0.54, "Traffic LEDs (D5, D7, D6)", "R1\u2013R3 = 220 \u03a9 Current Limiters", GREEN_BG, GREEN_FG, GREEN_BD)

    # Right Branch: 7-Segment Countdown
    draw_block(rx, y + 2.16, bw, 0.70, "U4: 74192 Down Counter", "Preset D2 = +5V (0100\u2082 = 4)\nCLK \u2192 DN  |  TCD \u2192 PL Auto-Reload", CARD_BG, NAVY, CYAN)
    add_arrow_down(slide, r_cx, y + 2.89, y + 3.09)
    draw_block(rx, y + 3.12, bw, 0.66, "U3: 7447 BCD Decoder", "Active-Low Outputs QA\u2013QG\nLT, RBI, BI/RBO tied to +5V", ALT_ROW, NAVY, BORDER)
    add_arrow_down(slide, r_cx, y + 3.81, y + 4.01)
    draw_block(rx, y + 4.04, bw, 0.54, "7-Segment Display (4 \u2192 0)", "Common-Anode (+5V) + 7\u00d7 220 \u03a9", RED_BG, RED_FG, RED_BD)

    # Bottom takeaway note
    add_card(slide, LEFT, y + diag_h + 0.12, CONTENT_W, 0.64, fill_rgb=CARD_BG, border_rgb=CYAN)
    add_rich_text(
        slide,
        LEFT + 0.08,
        y + diag_h + 0.14,
        CONTENT_W - 0.16,
        0.60,
        [
            {
                "runs": [
                    {"text": "Design Keypoint: ", "size": 9.6, "bold": True, "color": NAVY},
                    {
                        "text": "Both branches share the exact NE555 clock wire (Pin 3 via SPST switch), guaranteeing synchronous transitions on every clock pulse.",
                        "size": 9.3,
                        "color": DARK,
                    },
                ],
                "space_after": 0,
            }
        ],
        margin=0.05,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_slide_04_bom(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=4)
    y = add_section_header(
        slide,
        "03",
        "COMPONENTS & BILL OF MATERIALS",
        "Verified parts list extracted directly from the Proteus schematic",
    )

    rows = [
        ("U2", "NE555 Timer IC", "1", "8-pin DIP", "Astable clock oscillator (~1.20 Hz output on Pin 3)"),
        ("U1", "CD4017 Decade Counter", "1", "16-pin DIP", "Steps sequentially across Q0\u2013Q9 on each clock pulse"),
        ("U4", "74192 Up/Down Counter", "1", "16-pin DIP", "BCD down counter preset to 0100\u2082 (4) with TCD \u2192 PL reload"),
        ("U3", "7447 BCD-to-7-Seg Driver", "1", "16-pin DIP", "Converts 4-bit BCD (Q0\u2013Q3) to active-low segments QA\u2013QG"),
        ("D1\u2013D4, D8\u2013D13", "1N4148 Signal Diodes", "10", "Small-Signal", "Diode-OR matrix steering Q0\u2013Q9 to Red, Green, Yellow LEDs"),
        ("D5, D7, D6", "Red, Green, Yellow LEDs", "3", "5 mm LED", "Visual traffic indicators (D5=Red, D7=Green, D6=Yellow)"),
        ("DISP1", "7-Segment Display", "1", "Common-Anode", "Displays countdown digits 4 \u2192 3 \u2192 2 \u2192 1 \u2192 0 (+5V common)"),
        ("R1\u2013R3, R6\u2013R12", "Current-Limiting Resistors", "10", "220 \u03a9", "Protect LEDs (R1\u2013R3) and 7-segment segments (R6\u2013R12)"),
        ("R5, R4", "Timing Resistors", "2", "10 k\u03a9, 1 k\u03a9", "Set charge/discharge intervals of the NE555 astable stage"),
        ("C4", "Timing Capacitor", "1", "100 \u00b5F", "Electrolytic capacitor defining ~0.832 s clock period"),
        ("C1, C2, C3", "Decoupling & Control Caps", "3", "2\u00d7100 nF, 10 nF", "C1\u2013C2 filter +5V rail; C3 stabilizes NE555 Pin 5 (CV)"),
        ("SW1, VCC", "SPST Switch & +5V Rail", "1 + 1", "+5V DC", "Clock enable/pause switch and regulated +5V TTL/CMOS supply"),
    ]

    tbl_shape = slide.shapes.add_table(
        len(rows) + 1, 5, Inches(LEFT), Inches(y), Inches(CONTENT_W), Inches(7.52)
    )
    tbl = tbl_shape.table
    widths = [0.92, 1.38, 0.50, 0.90, 1.96]
    for i, w in enumerate(widths):
        tbl.columns[i].width = Inches(w)

    headers = ["Ref.", "Component", "Qty", "Value / Type", "Function in Circuit"]
    for c_idx, h in enumerate(headers):
        style_table_cell(
            tbl.cell(0, c_idx),
            h,
            fill_rgb=NAVY,
            text_rgb=WHITE,
            font_size=9.2,
            bold=True,
            align=PP_ALIGN.CENTER if c_idx in (0, 2, 3) else PP_ALIGN.LEFT,
            pad_lr=0.06,
            pad_tb=0.05,
        )

    for r_idx, row in enumerate(rows, start=1):
        bg = WHITE if r_idx % 2 == 1 else ALT_ROW
        for c_idx, val in enumerate(row):
            style_table_cell(
                tbl.cell(r_idx, c_idx),
                val,
                fill_rgb=bg,
                text_rgb=NAVY if c_idx == 0 else DARK,
                font_size=8.6,
                bold=(c_idx == 0),
                align=PP_ALIGN.CENTER if c_idx in (0, 2, 3) else PP_ALIGN.LEFT,
                pad_lr=0.05,
                pad_tb=0.04,
            )


def build_slide_05_ne555(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=5)
    y = add_section_header(
        slide,
        "04",
        "CLOCK GENERATOR (NE555)",
        "Astable multivibrator configuration, decoupling, and timing calculations",
    )

    y = add_fitted_image_card(
        slide,
        ASSETS / "sch_555.png",
        LEFT,
        y,
        CONTENT_W,
        3.56,
        "Proteus excerpt: U2 (NE555), R5 (10 k\u03a9), R4 (1 k\u03a9), C4 (100 \u00b5F), C1\u2013C3 & Clock Switch",
    )
    y += 0.16

    col_w = (CONTENT_W - 0.18) / 2.0
    # Left Card: Pin Configuration
    add_card(slide, LEFT, y, col_w, 3.02, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.04,
        y + 0.04,
        col_w - 0.08,
        2.94,
        [
            {"text": "WIRING & PINOUT DETAILS", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": NAVY, "space_after": 6},
            {"runs": [{"text": "\u2022 VCC (8) & RESET (4): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Tied to +5V to prevent accidental reset.", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "\u2022 GND (1): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Connected to common circuit ground.", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "\u2022 TH (6) & TR (2): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Shorted across C4 (100 \u00b5F) to sense 1/3\u20132/3 VCC.", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "\u2022 DC (7): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Discharges C4 through R4 (1 k\u03a9) to GND.", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "\u2022 CV (5): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Bypassed with C3 = 10 nF for noise immunity.", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "\u2022 Q (3): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Clock output routed via SPST switch to U1 & U4.", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    # Right Card: Timing Equations
    rx = LEFT + col_w + 0.18
    add_card(slide, rx, y, col_w, 3.02, fill_rgb=WHITE, border_rgb=CYAN)
    add_rich_text(
        slide,
        rx + 0.04,
        y + 0.04,
        col_w - 0.08,
        2.94,
        [
            {"text": "ASTABLE TIMING EQUATIONS", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": NAVY, "space_after": 6},
            {"text": "R5 = 10 k\u03a9,  R4 = 1 k\u03a9,  C4 = 100 \u00b5F", "size": 9.5, "bold": True, "color": CYAN, "space_after": 6},
            {"runs": [{"text": "T_HIGH ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "= 0.693 \u00d7 (R5 + R4) \u00d7 C4", "size": 9.3, "color": DARK}], "space_after": 2},
            {"text": "         = 0.693 \u00d7 11 k\u03a9 \u00d7 100 \u00b5F = 0.762 s", "size": 9.1, "color": MUTED, "space_after": 6},
            {"runs": [{"text": "T_LOW ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "= 0.693 \u00d7 R4 \u00d7 C4", "size": 9.3, "color": DARK}], "space_after": 2},
            {"text": "         = 0.693 \u00d7 1 k\u03a9 \u00d7 100 \u00b5F = 0.069 s", "size": 9.1, "color": MUTED, "space_after": 6},
            {"runs": [{"text": "Period T ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "= T_HIGH + T_LOW = 0.832 s", "size": 9.3, "color": DARK}], "space_after": 4},
            {"runs": [{"text": "Freq f ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "= 1 / 0.832 \u2248 1.20 Hz  (Duty \u2248 91.7%)", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    y += 3.16
    # Bottom 3 KPI Stat Boxes
    kpi_w = (CONTENT_W - 0.32) / 3.0
    kpis = [
        ("0.832 s", "Clock Period (T)"),
        ("1.20 Hz", "Pulse Frequency (f)"),
        ("+5V DC", "Supply + C1, C2 (100 nF)"),
    ]
    for idx, (val, lbl) in enumerate(kpis):
        kx = LEFT + idx * (kpi_w + 0.16)
        add_card(slide, kx, y, kpi_w, 0.86, fill_rgb=NAVY, border_rgb=NAVY)
        add_rich_text(
            slide,
            kx + 0.04,
            y + 0.04,
            kpi_w - 0.08,
            0.78,
            [
                {"text": val, "font": FONT_HEAD, "size": 15.0, "bold": True, "color": CYAN, "align": PP_ALIGN.CENTER, "space_after": 2},
                {"text": lbl, "size": 8.8, "color": WHITE, "align": PP_ALIGN.CENTER, "space_after": 0},
            ],
            margin=0.02,
            valign=MSO_ANCHOR.MIDDLE,
        )


def build_slide_06_cd4017(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=6)
    y = add_section_header(
        slide,
        "05",
        "TRAFFIC SEQUENCER (CD4017)",
        "Decade counter outputs Q0\u2013Q9 combined through 10\u00d7 1N4148 steering diodes",
    )

    y = add_fitted_image_card(
        slide,
        ASSETS / "sch_4017_leds.png",
        LEFT,
        y,
        CONTENT_W,
        3.78,
        "Proteus excerpt: U1 (CD4017), 10\u00d7 1N4148 diode-OR matrix, and LEDs D6, D7, D5",
    )
    y += 0.14

    add_card(slide, LEFT, y, CONTENT_W, 1.38, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.04,
        CONTENT_W - 0.12,
        1.30,
        [
            {"text": "HOW THE DIODE-OR MATRIX WORKS", "font": FONT_HEAD, "size": 10.5, "bold": True, "color": NAVY, "space_after": 4},
            {
                "text": (
                    "The CD4017 has Clock Inhibit (Pin 13, E) and Master Reset (Pin 15, MR) grounded, allowing "
                    "outputs Q0 through Q9 to go HIGH one at a time on each clock pulse from Pin 14 (CLK). "
                    "Because tying outputs directly together would short HIGH and LOW pins, ten 1N4148 diodes "
                    "isolate each output so only forward current reaches the active LED via its 220 \u03a9 resistor."
                ),
                "size": 9.6,
                "color": DARK,
                "space_after": 0,
            },
        ],
        margin=0.08,
    )
    y += 1.54

    # 3 Color-Coded Phase Cards
    pw = (CONTENT_W - 0.28) / 3.0
    phases = [
        ("RED PHASE", "D5 (LED-RED)", "Q0, Q1, Q2, Q3", "Diodes: D3, D1, D8, D13", "Resistor: R3 = 220 \u03a9", "4 Pulses (\u2248 3.33 s)", RED_BG, RED_FG, RED_BD),
        ("GREEN PHASE", "D7 (LED-GREEN)", "Q4, Q5, Q6, Q7", "Diodes: D4, D11, D12, D2", "Resistor: R2 = 220 \u03a9", "4 Pulses (\u2248 3.33 s)", GREEN_BG, GREEN_FG, GREEN_BD),
        ("YELLOW PHASE", "D6 (LED-YELLOW)", "Q8, Q9", "Diodes: D9, D10", "Resistor: R1 = 220 \u03a9", "2 Pulses (\u2248 1.66 s)", AMBER_BG, AMBER_FG, AMBER_BD),
    ]
    for idx, (title, led, qs, diodes, res, dur, bg, fg, bd) in enumerate(phases):
        px = LEFT + idx * (pw + 0.14)
        add_card(slide, px, y, pw, 2.24, fill_rgb=bg, border_rgb=bd, border_pt=1.2)
        add_rich_text(
            slide,
            px + 0.04,
            y + 0.06,
            pw - 0.08,
            2.12,
            [
                {"text": title, "font": FONT_HEAD, "size": 10.5, "bold": True, "color": fg, "align": PP_ALIGN.CENTER, "space_after": 4},
                {"text": led, "size": 9.5, "bold": True, "color": DARK, "align": PP_ALIGN.CENTER, "space_after": 6},
                {"text": f"States: {qs}", "size": 9.0, "color": DARK, "align": PP_ALIGN.CENTER, "space_after": 3},
                {"text": diodes, "size": 8.6, "color": MUTED, "align": PP_ALIGN.CENTER, "space_after": 3},
                {"text": res, "size": 9.0, "color": DARK, "align": PP_ALIGN.CENTER, "space_after": 6},
                {"text": dur, "size": 9.8, "bold": True, "color": fg, "align": PP_ALIGN.CENTER, "space_after": 0},
            ],
            margin=0.05,
        )


def build_slide_07_countdown(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=7)
    y = add_section_header(
        slide,
        "06",
        "7-SEGMENT COUNTDOWN (4 \u2192 0)",
        "Presettable 74192 down counter coupled with 7447 BCD decoder and Common-Anode display",
    )

    y = add_fitted_image_card(
        slide,
        ASSETS / "sch_74192_7447.png",
        LEFT,
        y,
        CONTENT_W,
        2.96,
        "Proteus excerpt: U4 (74192), U3 (7447), R6\u2013R12 (220 \u03a9) & Common-Anode 7-Segment",
    )
    y += 0.16

    col_w = (CONTENT_W - 0.18) / 2.0
    # Left Card: U4 74192
    add_card(slide, LEFT, y, col_w, 3.22, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.04,
        y + 0.04,
        col_w - 0.08,
        3.14,
        [
            {"text": "U4: 74192 DOWN COUNTER", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": NAVY, "space_after": 6},
            {"runs": [{"text": "\u2022 Preset Value = 4: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Data inputs wired as D3=0, D2=1 (+5V), D1=0, D0=0 (0100\u2082).", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Count Down Mode: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "NE555 clock enters DN (Pin 4); UP (Pin 5) is held HIGH (+5V).", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Reset Disabled: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "MR (Pin 14) is grounded (active-high reset inactive).", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Auto-Reload Loop: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "TCD (Pin 13) connects to PL (Pin 11). After 0, TCD pulses LOW to reload 4.", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    # Right Card: U3 7447 + 7-Segment
    rx = LEFT + col_w + 0.18
    add_card(slide, rx, y, col_w, 3.22, fill_rgb=WHITE, border_rgb=CYAN)
    add_rich_text(
        slide,
        rx + 0.04,
        y + 0.04,
        col_w - 0.08,
        3.14,
        [
            {"text": "U3: 7447 & DISPLAY", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": NAVY, "space_after": 6},
            {"runs": [{"text": "\u2022 BCD Inputs (A\u2013D): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Receive Q0\u2013Q3 directly from U4 (74192).", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Control Pins (+5V): ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "LT (3), BI/RBO (4), and RBI (5) tied to +5V for normal display.", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Active-Low Outputs: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "QA\u2013QG sink current when active to light segments a\u2013g.", "size": 9.3, "color": DARK}], "space_after": 5},
            {"runs": [{"text": "\u2022 Common-Anode: ", "bold": True, "size": 9.3, "color": NAVY}, {"text": "Common pin tied to +5V; R6\u2013R12 (220 \u03a9) limit segment current.", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    y += 3.36
    # Bottom Visual Sequence Strip: 4 -> 3 -> 2 -> 1 -> 0 -> Reload
    add_card(slide, LEFT, y, CONTENT_W, 1.18, fill_rgb=NAVY, border_rgb=NAVY)
    add_rich_text(
        slide,
        LEFT + 0.08,
        y + 0.06,
        CONTENT_W - 0.16,
        0.26,
        [{"text": "MODULO-5 COUNTDOWN SEQUENCE (REPEATS EVERY 5 CLOCK PULSES)", "size": 9.0, "bold": True, "color": CYAN, "align": PP_ALIGN.CENTER}],
        margin=0.0,
    )

    digits = ["4", "3", "2", "1", "0"]
    box_w = 0.62
    gap = 0.24
    total_strip = len(digits) * box_w + (len(digits) - 1) * gap
    start_x = LEFT + (CONTENT_W - total_strip) / 2.0
    for idx, d in enumerate(digits):
        bx = start_x + idx * (box_w + gap)
        dbox = add_card(slide, bx, y + 0.36, box_w, 0.50, fill_rgb=WHITE, border_rgb=CYAN, border_pt=1.5, radius=0.18)
        dtf = dbox.text_frame
        dtf.margin_left = dtf.margin_right = dtf.margin_top = dtf.margin_bottom = 0
        dtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        dp = dtf.paragraphs[0]
        dp.alignment = PP_ALIGN.CENTER
        dr = dp.add_run()
        dr.text = d
        dr.font.name = FONT_HEAD
        dr.font.size = Pt(16)
        dr.font.bold = True
        dr.font.color.rgb = RED_FG
        if idx < len(digits) - 1:
            arr = slide.shapes.add_shape(
                MSO_SHAPE.RIGHT_ARROW, Inches(bx + box_w + 0.04), Inches(y + 0.51), Inches(0.16), Inches(0.20)
            )
            arr.fill.solid()
            arr.fill.fore_color.rgb = CYAN
            arr.line.fill.background()

    add_rich_text(
        slide,
        LEFT + 0.08,
        y + 0.90,
        CONTENT_W - 0.16,
        0.24,
        [{"text": "On underflow after 0: TCD goes LOW \u2192 PL loads 0100\u2082 (4) automatically", "size": 8.5, "color": WHITE, "align": PP_ALIGN.CENTER}],
        margin=0.0,
    )


def build_slide_08_timing(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=8)
    y = add_section_header(
        slide,
        "07",
        "TIMING & STATE TRANSITIONS",
        "Complete 10-state CD4017 cycle (~8.32 s) paired with two 4 \u2192 0 countdown cycles",
    )

    states = [
        ("1", "Q0 (Pin 3)", "D3", "RED (D5)", "4 \u2192 3", "Red 1/4 (~0.83 s)"),
        ("2", "Q1 (Pin 2)", "D1", "RED (D5)", "3 \u2192 2", "Red 2/4 (~1.66 s)"),
        ("3", "Q2 (Pin 4)", "D8", "RED (D5)", "2 \u2192 1", "Red 3/4 (~2.50 s)"),
        ("4", "Q3 (Pin 7)", "D13", "RED (D5)", "1 \u2192 0", "Red 4/4 (~3.33 s)"),
        ("5", "Q4 (Pin 10)", "D4", "GREEN (D7)", "4", "Green 1/4 (~0.83 s)"),
        ("6", "Q5 (Pin 1)", "D11", "GREEN (D7)", "3", "Green 2/4 (~1.66 s)"),
        ("7", "Q6 (Pin 5)", "D12", "GREEN (D7)", "2", "Green 3/4 (~2.50 s)"),
        ("8", "Q7 (Pin 6)", "D2", "GREEN (D7)", "1", "Green 4/4 (~3.33 s)"),
        ("9", "Q8 (Pin 9)", "D9", "YELLOW (D6)", "0", "Yellow 1/2 (~0.83 s)"),
        ("10", "Q9 (Pin 11)", "D10", "YELLOW (D6)", "4 (Reload)", "Yellow 2/2 (~1.66 s)"),
    ]

    tbl_shape = slide.shapes.add_table(
        len(states) + 1, 6, Inches(LEFT), Inches(y), Inches(CONTENT_W), Inches(5.30)
    )
    tbl = tbl_shape.table
    widths = [0.54, 1.04, 0.64, 1.12, 0.96, 1.36]
    for i, w in enumerate(widths):
        tbl.columns[i].width = Inches(w)

    headers = ["Pulse", "CD4017 Out", "Diode", "Active LED", "7-Seg (Mod-5)", "Cumulative Phase"]
    for c_idx, h in enumerate(headers):
        style_table_cell(
            tbl.cell(0, c_idx),
            h,
            fill_rgb=NAVY,
            text_rgb=WHITE,
            font_size=8.8,
            bold=True,
            align=PP_ALIGN.CENTER,
            pad_lr=0.04,
            pad_tb=0.05,
        )

    for r_idx, row in enumerate(states, start=1):
        bg = WHITE if r_idx % 2 == 1 else ALT_ROW
        led_txt = row[3]
        if "RED" in led_txt:
            led_bg, led_fg = RED_BG, RED_FG
        elif "GREEN" in led_txt:
            led_bg, led_fg = GREEN_BG, GREEN_FG
        else:
            led_bg, led_fg = AMBER_BG, AMBER_FG

        for c_idx, val in enumerate(row):
            cell_bg = led_bg if c_idx == 3 else bg
            cell_fg = led_fg if c_idx == 3 else (NAVY if c_idx == 1 else DARK)
            style_table_cell(
                tbl.cell(r_idx, c_idx),
                val,
                fill_rgb=cell_bg,
                text_rgb=cell_fg,
                font_size=8.6,
                bold=(c_idx in (0, 3)),
                align=PP_ALIGN.CENTER,
                pad_lr=0.04,
                pad_tb=0.03,
            )

    y += 5.44
    # Proportional Cycle Timeline Bar
    add_card(slide, LEFT, y, CONTENT_W, 1.16, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.08,
        y + 0.06,
        CONTENT_W - 0.16,
        0.24,
        [{"text": "TRAFFIC CYCLE DISTRIBUTION (10 CLOCK PULSES \u2248 8.32 SECONDS)", "font": FONT_HEAD, "size": 9.5, "bold": True, "color": NAVY, "align": PP_ALIGN.CENTER}],
        margin=0.0,
    )
    bar_w = CONTENT_W - 0.24
    bx = LEFT + 0.12
    by = y + 0.34
    segments = [
        (0.40, "RED: 4 Pulses (~3.33 s | 40%)", RED_FG),
        (0.40, "GREEN: 4 Pulses (~3.33 s | 40%)", GREEN_FG),
        (0.20, "YEL: 2 (~1.66 s)", AMBER_FG),
    ]
    cur_x = bx
    for frac, label, clr in segments:
        sw = bar_w * frac
        seg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cur_x + 0.02), Inches(by), Inches(sw - 0.04), Inches(0.40))
        seg.adjustments[0] = 0.15
        seg.fill.solid()
        seg.fill.fore_color.rgb = clr
        seg.line.fill.background()
        stf = seg.text_frame
        stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
        stf.vertical_anchor = MSO_ANCHOR.MIDDLE
        sp = stf.paragraphs[0]
        sp.alignment = PP_ALIGN.CENTER
        sr = sp.add_run()
        sr.text = label
        sr.font.name = FONT_BODY
        sr.font.size = Pt(8.2)
        sr.font.bold = True
        sr.font.color.rgb = WHITE
        cur_x += sw

    add_rich_text(
        slide,
        LEFT + 0.08,
        y + 0.80,
        CONTENT_W - 0.16,
        0.30,
        [{"text": "Note: 7-segment phase alignment depends on initial 74192 power-on state (Slide 10 shows Q5 + digit 3).", "size": 8.0, "italic": True, "color": MUTED, "align": PP_ALIGN.CENTER}],
        margin=0.0,
        valign=MSO_ANCHOR.MIDDLE,
    )

    # Engineering Note Box
    y += 1.26
    add_card(slide, LEFT, y, CONTENT_W, 0.96, fill_rgb=WHITE, border_rgb=CYAN)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.04,
        CONTENT_W - 0.12,
        0.88,
        [
            {
                "runs": [
                    {"text": "Frequency vs. Phase Ratio: ", "size": 9.3, "bold": True, "color": NAVY},
                    {
                        "text": "Adjusting R5, R4, or C4 changes the global clock period T for all colors simultaneously, while the 4 : 4 : 2 phase ratio stays fixed by the 1N4148 diode-OR wiring on CD4017.",
                        "size": 9.1,
                        "color": DARK,
                    },
                ],
                "space_after": 0,
            }
        ],
        margin=0.06,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_slide_09_working_principle(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=9)
    y = add_section_header(
        slide,
        "08",
        "WORKING PRINCIPLE",
        "Step-by-step signal flow from +5V power-up through full cycle repetition",
    )

    steps = [
        ("01", "Power-Up & Stabilization", "The +5V DC rail energizes all four ICs. Decoupling capacitors C1 and C2 (100 nF) suppress switching transients while C3 (10 nF) stabilizes the NE555 reference voltage."),
        ("02", "NE555 Clock Generation", "C4 (100 \u00b5F) charges through R5 + R4 (11 k\u03a9) and discharges through R4 (1 k\u03a9), producing a continuous ~1.20 Hz rectangular pulse train at Pin 3."),
        ("03", "Shared Clock Distribution", "Closing the SPST switch delivers the clock simultaneously to CD4017 (Pin 14, CLK) and 74192 (Pin 4, DN), locking both counters to one timing reference."),
        ("04", "Diode-OR LED Sequencing", "CD4017 shifts a single HIGH state across Q0\u2013Q9. Diodes D3/D1/D8/D13 light Red (D5), D4/D11/D12/D2 light Green (D7), and D9/D10 light Yellow (D6)."),
        ("05", "4 \u2192 0 Countdown & Auto-Reload", "74192 decrements on each pulse down to 0. On the next borrow transition, TCD (Pin 13) pulls PL (Pin 11) LOW, instantly reloading preset value 0100\u2082 (4)."),
        ("06", "7447 Decoding & Continuous Loop", "U3 (7447) decodes Q0\u2013Q3 into active-low segment currents through R6\u2013R12 (220 \u03a9) on the Common-Anode 7-segment display. After Q9, CD4017 wraps to Q0 indefinitely."),
    ]

    card_h = 1.14
    gap = 0.14
    for idx, (num, title, desc) in enumerate(steps):
        cy = y + idx * (card_h + gap)
        add_card(slide, LEFT, cy, CONTENT_W, card_h, fill_rgb=CARD_BG if idx % 2 == 0 else WHITE, border_rgb=BORDER)

        badge = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(LEFT + 0.14), Inches(cy + (card_h - 0.50) / 2.0), Inches(0.50), Inches(0.50)
        )
        badge.fill.solid()
        badge.fill.fore_color.rgb = NAVY if idx % 2 == 0 else CYAN
        badge.line.fill.background()
        btf = badge.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = num
        br.font.name = FONT_HEAD
        br.font.size = Pt(12)
        br.font.bold = True
        br.font.color.rgb = WHITE

        add_rich_text(
            slide,
            LEFT + 0.72,
            cy + 0.06,
            CONTENT_W - 0.84,
            card_h - 0.12,
            [
                {"text": title, "size": 10.5, "bold": True, "color": NAVY, "space_after": 3},
                {"text": desc, "size": 9.2, "color": DARK, "space_after": 0, "line_spacing": 1.12},
            ],
            margin=0.04,
            valign=MSO_ANCHOR.MIDDLE,
        )


def build_slide_10_simulation(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=10)
    y = add_section_header(
        slide,
        "09",
        "PROTEUS SIMULATION",
        "Complete schematic layout and live simulation state verification",
    )

    y = add_fitted_image_card(
        slide,
        ASSETS / "sch_full.png",
        LEFT,
        y,
        CONTENT_W,
        3.92,
        "Full Proteus ISIS Schematic: Traffic Light Controller with 7-Segment Countdown (4 \u2192 0)",
    )
    y += 0.16

    col_w = (CONTENT_W - 0.18) / 2.0
    # Left Card: Live Snapshot Analysis
    add_card(slide, LEFT, y, col_w, 3.54, fill_rgb=GREEN_BG, border_rgb=GREEN_BD, border_pt=1.2)
    add_rich_text(
        slide,
        LEFT + 0.04,
        y + 0.06,
        col_w - 0.08,
        3.42,
        [
            {"text": "OBSERVED LIVE SNAPSHOT", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": GREEN_FG, "space_after": 6},
            {"text": "In the captured Proteus simulation frame above:", "size": 9.3, "bold": True, "color": DARK, "space_after": 5},
            {"text": "\u2022 Clock Switch: Closed (running).", "size": 9.2, "color": DARK, "space_after": 4},
            {"text": "\u2022 CD4017 Active Pin: Q5 (Pin 1) is HIGH (red logic indicator), while other Q pins are LOW.", "size": 9.2, "color": DARK, "space_after": 4},
            {"text": "\u2022 Diode & LED: D11 conducts forward current to light D7 (LED-GREEN) via R2.", "size": 9.2, "color": DARK, "space_after": 4},
            {"text": "\u2022 7-Segment Output: U4 + U3 drive segments a, b, c, d, g to display the digit '3'.", "size": 9.2, "color": DARK, "space_after": 0},
        ],
        margin=0.08,
    )

    # Right Card: Simulation Procedure
    rx = LEFT + col_w + 0.18
    add_card(slide, rx, y, col_w, 3.54, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        rx + 0.04,
        y + 0.06,
        col_w - 0.08,
        3.42,
        [
            {"text": "VERIFICATION CHECKLIST", "font": FONT_HEAD, "size": 10.2, "bold": True, "color": NAVY, "space_after": 6},
            {"text": "1. Verify +5V rail and GND terminals across U1\u2013U4 and Common-Anode display.", "size": 9.2, "color": DARK, "space_after": 5},
            {"text": "2. Confirm NE555 Pin 3 oscillates cleanly at ~1.20 Hz using a logic probe.", "size": 9.2, "color": DARK, "space_after": 5},
            {"text": "3. Observe sequential Q0\u2013Q9 stepping: 4 Red \u2192 4 Green \u2192 2 Yellow pulses.", "size": 9.2, "color": DARK, "space_after": 5},
            {"text": "4. Confirm 74192 counts 4 \u2192 3 \u2192 2 \u2192 1 \u2192 0 and reloads 4 without skipping.", "size": 9.2, "color": DARK, "space_after": 5},
            {"text": "5. Toggle the SPST clock switch to pause/resume transitions cleanly.", "size": 9.2, "color": DARK, "space_after": 0},
        ],
        margin=0.08,
    )


def build_slide_11_hardware(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=11)
    y = add_section_header(
        slide,
        "10",
        "HARDWARE IMPLEMENTATION",
        "Modular breadboard assembly workflow and electrical safety practices",
    )

    col_w = (CONTENT_W - 0.18) / 2.0
    # Left Column: Breadboard Steps
    add_card(slide, LEFT, y, col_w, 5.88, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.04,
        y + 0.06,
        col_w - 0.08,
        5.76,
        [
            {"text": "BREADBOARD ASSEMBLY", "font": FONT_HEAD, "size": 10.5, "bold": True, "color": NAVY, "space_after": 8},
            {"runs": [{"text": "1. Power Rails First: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Establish regulated +5V and GND bus strips with C1, C2 (100 nF) decoupling.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "2. Test NE555 Alone: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Wire U2, R5, R4, C3, C4 and confirm ~0.83 s blinking on a test LED.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "3. Add CD4017 & LEDs: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Insert U1, connect E & MR to GND, and wire the 10\u00d7 1N4148 diodes to D5/D7/D6.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "4. Build 74192 + 7447: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Wire D2=+5V, D0/D1/D3=GND, TCD\u2192PL, and test 4 \u2192 0 counting separately.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "5. Connect 7-Segment: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Use 7\u00d7 220 \u03a9 resistors (R6\u2013R12) between U3 and the Common-Anode display.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "6. Combine & Verify: ", "bold": True, "size": 9.5, "color": NAVY}, {"text": "Link the shared clock bus via the SPST switch and verify multiple full cycles.", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    # Right Column: Safety & Pinout Checks
    rx = LEFT + col_w + 0.18
    add_card(slide, rx, y, col_w, 5.88, fill_rgb=AMBER_BG, border_rgb=AMBER_BD, border_pt=1.2)
    add_rich_text(
        slide,
        rx + 0.04,
        y + 0.06,
        col_w - 0.08,
        5.76,
        [
            {"text": "SAFETY & PINOUT RULES", "font": FONT_HEAD, "size": 10.5, "bold": True, "color": AMBER_FG, "space_after": 8},
            {"runs": [{"text": "\u2022 Strict +5V Supply: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "74192 and 7447 are 5V TTL ICs; applying 9V or 12V permanently damages them.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "\u2022 Verify Display Type: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "7447 requires Common-Anode (+5V common). Common-Cathode will not work.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "\u2022 Diode Polarity: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "Orient every 1N4148 cathode band toward the LED side; reversed diodes block output.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "\u2022 Always Limit Current: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "Never omit the 220 \u03a9 resistors on LEDs or 7-segment segments.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "\u2022 Electrolytic Polarity: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "Match C4 (100 \u00b5F) negative lead to GND to prevent leakage or failure.", "size": 9.3, "color": DARK}], "space_after": 8},
            {"runs": [{"text": "\u2022 Power Off First: ", "bold": True, "size": 9.5, "color": AMBER_FG}, {"text": "Disconnect +5V before inserting ICs or modifying jumper wires.", "size": 9.3, "color": DARK}], "space_after": 0},
        ],
        margin=0.08,
    )

    y += 6.06
    add_card(slide, LEFT, y, CONTENT_W, 1.50, fill_rgb=NAVY, border_rgb=NAVY)
    add_rich_text(
        slide,
        LEFT + 0.08,
        y + 0.08,
        CONTENT_W - 0.16,
        1.34,
        [
            {"text": "ENGINEERING CALIBRATION TIP (TUNING TO EXACT 1.00 HZ)", "font": FONT_HEAD, "size": 10.0, "bold": True, "color": CYAN, "space_after": 4},
            {
                "text": (
                    "With R5 = 10 k\u03a9, R4 = 1 k\u03a9, and C4 = 100 \u00b5F, the nominal period is 0.832 s (1.20 Hz). "
                    "To calibrate to exactly 1.00 s (1.00 Hz) in hardware, replace R5 with a 10 k\u03a9 resistor in "
                    "series with a 5 k\u03a9 trimmer potentiometer (total R5 \u2248 12.4 k\u03a9) to compensate for capacitor tolerance."
                ),
                "size": 9.3,
                "color": WHITE,
                "space_after": 0,
            },
        ],
        margin=0.06,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_slide_12_conclusion_refs(prs: Presentation) -> None:
    slide = add_base_slide(prs, page_num=12)
    y = add_section_header(
        slide,
        "11",
        "CONCLUSION & REFERENCES",
        "Summary of validated performance, future improvements, and technical sources",
    )

    # Conclusion Card
    add_card(slide, LEFT, y, CONTENT_W, 2.38, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.06,
        CONTENT_W - 0.12,
        2.26,
        [
            {"text": "CONCLUSION", "font": FONT_HEAD, "size": 11.5, "bold": True, "color": NAVY, "space_after": 6},
            {
                "text": (
                    "The Traffic Light Controller with 7-Segment Countdown successfully demonstrates practical "
                    "digital sequential logic without a microcontroller. Using a shared NE555 clock (~1.20 Hz), "
                    "the CD4017 and 10-diode 1N4148 matrix accurately drive Red (4 pulses), Green (4 pulses), "
                    "and Yellow (2 pulses) indicators."
                ),
                "size": 9.8,
                "color": DARK,
                "space_after": 6,
            },
            {
                "text": (
                    "Simultaneously, the 74192 BCD down counter preset to 0100\u2082 (4) with TCD \u2192 PL auto-reload "
                    "and the 7447 decoder display a clean 4 \u2192 0 countdown on a Common-Anode 7-segment display, "
                    "fully verified through Proteus simulation."
                ),
                "size": 9.8,
                "color": DARK,
                "space_after": 0,
            },
        ],
        margin=0.08,
    )

    y += 2.54
    add_rich_text(
        slide,
        LEFT,
        y,
        CONTENT_W,
        0.26,
        [{"text": "FUTURE ENHANCEMENTS", "font": FONT_HEAD, "size": 11.0, "bold": True, "color": NAVY}],
        margin=0.0,
    )
    y += 0.30

    enhancements = [
        ("1.00 Hz Calibration", "Add a 5 k\u03a9 potentiometer in series with R5 to lock clock period to 1.00 s."),
        ("Phase-Synced Reload", "Gate CD4017 transition states into 74192 PL to load custom durations per color."),
        ("Two-Way Intersection", "Mirror complementary Red/Green pairs for cross-street intersection control."),
    ]
    ew = (CONTENT_W - 0.28) / 3.0
    for idx, (etitle, edesc) in enumerate(enhancements):
        ex = LEFT + idx * (ew + 0.14)
        add_card(slide, ex, y, ew, 1.56, fill_rgb=WHITE, border_rgb=CYAN)
        add_rich_text(
            slide,
            ex + 0.04,
            y + 0.06,
            ew - 0.08,
            1.44,
            [
                {"text": etitle, "size": 9.8, "bold": True, "color": NAVY, "align": PP_ALIGN.CENTER, "space_after": 5},
                {"text": edesc, "size": 8.9, "color": DARK, "align": PP_ALIGN.CENTER, "space_after": 0, "line_spacing": 1.15},
            ],
            margin=0.05,
        )

    y += 1.74
    # References Card
    add_card(slide, LEFT, y, CONTENT_W, 2.74, fill_rgb=CARD_BG, border_rgb=BORDER)
    add_rich_text(
        slide,
        LEFT + 0.06,
        y + 0.06,
        CONTENT_W - 0.12,
        2.62,
        [
            {"text": "REFERENCES & DATASHEETS", "font": FONT_HEAD, "size": 11.0, "bold": True, "color": NAVY, "space_after": 6},
            {"text": "1. Texas Instruments \u2014 NE555 Precision Timer Datasheet (SLFS022).", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "2. Texas Instruments \u2014 CD4017B CMOS Decade Counter/Divider Datasheet (SCHS027).", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "3. Texas Instruments \u2014 SN74LS192 Synchronous 4-Bit Up/Down BCD Counter Datasheet.", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "4. Texas Instruments \u2014 SN74LS47 BCD-to-Seven-Segment Decoder/Driver Datasheet.", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "5. Vishay Semiconductors \u2014 1N4148 High-Speed Switching Diode Datasheet.", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "6. Proteus ISIS Project Schematic: Traffic Light Controller with 7 segment.pdsprj.", "size": 9.3, "color": DARK, "space_after": 4},
            {"text": "7. Seven-Segment Countdown Reference Tutorial: https://www.youtube.com/watch?v=Q8DLmqYTVFA", "size": 9.0, "color": MUTED, "space_after": 0},
        ],
        margin=0.08,
    )


def main() -> None:
    prs = Presentation()
    prs.slide_width = Emu(SLIDE_W_EMU)
    prs.slide_height = Emu(SLIDE_H_EMU)

    builders = [
        build_slide_01_cover,
        build_slide_02_abstract_objectives,
        build_slide_03_intro_architecture,
        build_slide_04_bom,
        build_slide_05_ne555,
        build_slide_06_cd4017,
        build_slide_07_countdown,
        build_slide_08_timing,
        build_slide_09_working_principle,
        build_slide_10_simulation,
        build_slide_11_hardware,
        build_slide_12_conclusion_refs,
    ]
    for fn in builders:
        fn(prs)

    prs.save(str(OUT_PPTX))
    print(f"Generated: {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
