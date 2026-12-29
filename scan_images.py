"""Copy source photos into the analysis folder and write the image manifest."""

import argparse
import json
import shutil
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".tiff", ".tif"}


def import_images(source: Path, destination: Path) -> list:
    photos = sorted(
        path for path in source.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )
    if not photos:
        raise SystemExit(f"No images found in {source}")

    destination.mkdir(parents=True, exist_ok=True)
    manifest = []
    for photo in photos:
        target = destination / photo.name
        if photo.resolve() != target.resolve():
            shutil.copy2(photo, target)
        manifest.append({
            "name": photo.name,
            "size": target.stat().st_size,
            "ext": photo.suffix.lower(),
        })
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", default=PROJECT_DIR / "images")
    args = parser.parse_args()
    if not args.source.is_dir():
        parser.error(f"Not an image directory: {args.source}")

    records = import_images(args.source, PROJECT_DIR / "images2")
    manifest_path = PROJECT_DIR / "images_list.json"
    manifest_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"Wrote {len(records)} image records to {manifest_path}")
