"""Extract template branding assets and crop high-resolution Proteus schematic panels."""

from pathlib import Path
import zipfile
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PPTX = ROOT / "MOHAMED ASHRAF MOBILE INTERNET.pptx"
SCHEMATIC_PNG = ROOT / "Traffic Light Controller with 7 segment.png"
ASSETS_DIR = ROOT / "assets"


def extract_template_media(pptx_path: Path, out_dir: Path) -> None:
    """Extract the hexagonal frame background and HNU logo from the reference PPTX."""
    with zipfile.ZipFile(pptx_path, "r") as zf:
        (out_dir / "bg_frame.jpeg").write_bytes(zf.read("ppt/media/image1.jpeg"))
        (out_dir / "hnu_logo.png").write_bytes(zf.read("ppt/media/image2.png"))


def crop_schematic_panels(png_path: Path, out_dir: Path) -> None:
    """Save the full Proteus schematic and 3 clean stage crops."""
    img = Image.open(png_path).convert("RGB")
    w, h = img.size

    # Full schematic copy
    img.save(out_dir / "sch_full.png", format="PNG", optimize=True)

    # Crop 1: U2 NE555 astable oscillator + C1/C2/C3/C4 + R4/R5 + Clock switch
    crop_555 = img.crop((int(w * 0.03), int(h * 0.24), int(w * 0.43), int(h * 0.93)))
    crop_555.save(out_dir / "sch_555.png", format="PNG", optimize=True)

    # Crop 2: U1 CD4017 + 10x 1N4148 diode-OR matrix + D5/D6/D7 LEDs & R1-R3
    crop_4017 = img.crop((int(w * 0.36), int(h * 0.01), int(w * 0.84), int(h * 0.72)))
    crop_4017.save(out_dir / "sch_4017_leds.png", format="PNG", optimize=True)

    # Crop 3: U4 74192 + U3 7447 + R6-R12 + Common-Anode 7-Segment Display
    crop_7seg = img.crop((int(w * 0.50), int(h * 0.64), int(w * 0.98), int(h * 0.99)))
    crop_7seg.save(out_dir / "sch_74192_7447.png", format="PNG", optimize=True)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    extract_template_media(TEMPLATE_PPTX, ASSETS_DIR)
    crop_schematic_panels(SCHEMATIC_PNG, ASSETS_DIR)
    for name in (
        "bg_frame.jpeg",
        "hnu_logo.png",
        "sch_full.png",
        "sch_555.png",
        "sch_4017_leds.png",
        "sch_74192_7447.png",
    ):
        p = ASSETS_DIR / name
        with Image.open(p) as im:
            print(f"{name}: {im.size[0]}x{im.size[1]} ({p.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
