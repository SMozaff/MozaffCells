# MozaffCells icons

The owner-supplied artwork in `Ref/` is the source for every icon variant. `MozaffCell Refrence
Icon.png` is the application/launcher icon. `Excel files specific Icons.png` is the compatible-file
icon used for files MozaffCells recognizes (XLSX, XLSM, XLSB, ODS, CSV and TSV).

The reference PNGs are kept unchanged. `packaging/reference-icons.py` generates the platform raster
formats, embedded-image SVGs and Linux MIME type icons from those sources. macOS variants use the
standard 824/1024 transparent margin. The nightly channel uses the same approved launcher artwork;
its identity is presented by the channel name, not by a different logo.

## Platform variants

Windows and Linux use full-square reference images. macOS app and document icons are centered with
an 824/1024 body and transparent margin.

## Files

| File | Use |
|---|---|
| `mozaffcells.svg` | Canonical artwork; also `hicolor/scalable` |
| `mozaffcells-1024.png` | 1024 px render of the full tile |
| `mozaffcells-macos-512.png` | Runtime Dock icon on macOS (for `apps/mozaffcells` to embed) |
| `mozaffcells.icns` | macOS bundle icon (`CFBundleIconFile`) |
| `mozaffcells.ico` | Windows exe icon, 16–256 px (embedded by `apps/mozaffcells/build.rs`) |
| `hicolor/<size>/apps/io.github.smozaff.mozaffcells.png` | Linux icon theme, 16–512 px; the 256 px one is also the runtime window icon on Windows and Linux |
| `hicolor/scalable/apps/io.github.smozaff.mozaffcells.svg` | Linux scalable icon |
| `mozaffcells-workbook.ico` / `.icns` | Windows and macOS compatible-file association icon |
| `hicolor/<size>/mimetypes/<mime-name>.png` | Linux compatible-file icons for recognized MIME types |
| `LICENSE.txt` | MIT OR Apache-2.0 |

The app ID is `io.github.smozaff.mozaffcells`. It's used for the hicolor icon names, the Wayland app
ID and `packaging/linux/io.github.smozaff.mozaffcells.desktop`.

## Regenerate

Run `packaging/icons.sh` after changing either reference image. It requires Python 3 with Pillow.
Generated icons are committed, so builds do not depend on these tools.

## Nightly channel

The nightly (`nightly-v1`) derivatives keep the approved launcher artwork identical to stable; the
app and Launcher name the channel in text (`MozaffCells Nightly`, the
`io.github.smozaff.mozaffcells.nightly-v1` window id).

`mozaffcells-nightly.svg` embeds the approved raster artwork. `packaging/nightly-icons.py` delegates
to the shared Pillow-based generator and packs the nine-frame ICO and eleven-slot ICNS. Each
output's SHA-256 and generation method are recorded in [`nightly-provenance.json`](nightly-provenance.json), and
`python3 packaging/nightly-icons.py --check` verifies the committed files still match it.
