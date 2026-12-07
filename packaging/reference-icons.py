#!/usr/bin/env python3
"""Generate MozaffCells launch and compatible-file icons from assets/Ref/.

Requires Pillow for image resampling and ICO encoding. All generated variants retain the supplied
artwork; macOS icons receive the conventional 824/1024 transparent margin.
"""
from __future__ import annotations

import base64
from pathlib import Path
import struct

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "assets" / "app-icon"
LAUNCH = ROOT / "assets" / "Ref" / "MozaffCell Refrence Icon.png"
WORKBOOK = ROOT / "assets" / "Ref" / "Excel files specific Icons.png"
APP_ID = "io.github.smozaff.mozaffcells"
ICO_SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
HICOLOR_SIZES = (16, 24, 32, 48, 64, 128, 256, 512)
ICNS_SLOTS = (("icp4", 16), ("icp5", 32), ("ic11", 32), ("icp6", 64),
              ("ic12", 64), ("ic07", 128), ("ic08", 256), ("ic13", 256),
              ("ic09", 512), ("ic14", 512), ("ic10", 1024))


def square(image: Image.Image, size: int) -> Image.Image:
    return image.resize((size, size), Image.Resampling.LANCZOS)


def mac_square(image: Image.Image, size: int) -> Image.Image:
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    inner = max(1, round(size * 824 / 1024))
    art = square(image, inner)
    canvas.alpha_composite(art, ((size - inner) // 2, (size - inner) // 2))
    return canvas


def write_icns(image: Image.Image, path: Path) -> None:
    chunks = bytearray()
    for kind, size in ICNS_SLOTS:
        png = mac_square(image, size)
        from io import BytesIO
        data = BytesIO()
        png.save(data, format="PNG", optimize=True)
        blob = data.getvalue()
        chunks += kind.encode("ascii") + struct.pack(">I", len(blob) + 8) + blob
    path.write_bytes(b"icns" + struct.pack(">I", len(chunks) + 8) + chunks)


def write_svg(image: Image.Image, path: Path) -> None:
    from io import BytesIO
    data = BytesIO()
    image.save(data, format="PNG", optimize=True)
    encoded = base64.b64encode(data.getvalue()).decode("ascii")
    path.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
        f'<image width="512" height="512" href="data:image/png;base64,{encoded}"/>'
        '</svg>\n'
    )


def make_icon(image: Image.Image, prefix: str, *, linux_mime_names: tuple[str, ...] = ()) -> None:
    # Base vector master and standard preview/macos raster assets.
    write_svg(image, ICONS / f"{prefix}.svg")
    master = mac_square(image, 1024) if prefix.endswith("nightly") else square(image, 1024)
    master.save(ICONS / f"{prefix}-1024.png", optimize=True)
    mac_square(image, 512).save(ICONS / f"{prefix}-macos-512.png", optimize=True)
    square(image, 256).save(ICONS / f"{prefix}.png", optimize=True)

    square(image, 256).save(
        ICONS / f"{prefix}.ico", format="ICO", sizes=list((s, s) for s in ICO_SIZES)
    )
    write_icns(image, ICONS / f"{prefix}.icns")

    if prefix == "mozaffcells":
        for size in HICOLOR_SIZES:
            path = ICONS / "hicolor" / f"{size}x{size}" / "apps" / f"{APP_ID}.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            square(image, size).save(path, optimize=True)
        scalable = ICONS / "hicolor" / "scalable" / "apps" / f"{APP_ID}.svg"
        scalable.parent.mkdir(parents=True, exist_ok=True)
        write_svg(image, scalable)

    for mime_icon in linux_mime_names:
        for size in HICOLOR_SIZES:
            path = ICONS / "hicolor" / f"{size}x{size}" / "mimetypes" / f"{mime_icon}.png"
            path.parent.mkdir(parents=True, exist_ok=True)
            square(image, size).save(path, optimize=True)
        path = ICONS / "hicolor" / "scalable" / "mimetypes" / f"{mime_icon}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        write_svg(image, path)


def main() -> None:
    launch = Image.open(LAUNCH).convert("RGBA")
    workbook = Image.open(WORKBOOK).convert("RGBA")
    make_icon(launch, "mozaffcells")
    make_icon(workbook, "mozaffcells-workbook", linux_mime_names=(
        "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "application-vnd.ms-excel.sheet.macroenabled.12",
        "application-vnd.ms-excel.sheet.binary.macroenabled.12",
        "application-vnd.oasis.opendocument.spreadsheet", "text-csv", "text-tab-separated-values",
    ))
    # Both channels share the approved launcher artwork; channel identity is in the product name.
    make_icon(launch, "mozaffcells-nightly")
    print("Generated launcher and compatible-file icons from the supplied references.")


if __name__ == "__main__":
    main()
