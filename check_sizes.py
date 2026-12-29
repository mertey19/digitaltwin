"""Report image sizes without loading the raster files into memory."""

from pathlib import Path

IMAGE_DIR = Path(__file__).resolve().parent


def report_image_size(path: Path) -> None:
    if not path.is_file():
        print(f"{path.name}: NOT FOUND")
        return

    byte_count = path.stat().st_size
    encoded_length = 4 * ((byte_count + 2) // 3)
    print(f"{path.name}: {byte_count // 1024} KB => base64 length: {encoded_length}")


if __name__ == "__main__":
    for filename in ("ground_texture.jpg", "heightmap.jpg", "mosaic.jpg"):
        report_image_size(IMAGE_DIR / filename)
