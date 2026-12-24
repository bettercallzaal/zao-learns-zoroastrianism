#!/usr/bin/env python3
"""Make a web copy of a photo with no hidden data (location, time, camera).

Usage: python3 tools/add-photo.py <photo> <short-name>
Writes photos/<short-name>.jpg and never changes the original.
"""
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

MAX_WIDTH = 1600


def clean_copy(source, target):
    with Image.open(source) as im:
        profile = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im)
        if profile and im.mode == "RGBA":
            im = im.convert("RGB")
        if profile and im.mode == "RGB":
            # Turn phone colours into web colours before the profile is dropped.
            im = ImageCms.profileToProfile(
                im, ImageCms.ImageCmsProfile(io.BytesIO(profile)), ImageCms.createProfile("sRGB"))
        im = im.convert("RGB")
        if im.width > MAX_WIDTH:
            im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)))
        # Pixels only: a new image carries none of the old one's hidden data.
        out = Image.new("RGB", im.size)
        out.paste(im)
        copy = io.BytesIO()
        out.save(copy, "JPEG", quality=85)
    with Image.open(copy) as made:
        extra = set(made.info) - {"jfif", "jfif_version", "jfif_unit", "jfif_density"}
        if len(made.getexif()) or extra:
            raise SystemExit("Stopped: hidden data was still in the copy. Nothing saved.")
    try:
        # "x" never writes over a file that is already there.
        with open(target, "xb") as saved:
            saved.write(copy.getvalue())
    except FileExistsError:
        raise SystemExit(f"Stopped: {target.name} is already there. Pick another name.")


def main(argv):
    if len(argv) != 3 or not re.fullmatch(r"[a-z0-9-]+", argv[2]):
        raise SystemExit(__doc__ + "\nThe short name uses only a-z, 0-9 and dashes.")
    source = Path(argv[1]).expanduser()
    target = Path(__file__).resolve().parent.parent / "photos" / (argv[2] + ".jpg")
    target.parent.mkdir(exist_ok=True)
    if source.suffix.lower() in (".heic", ".heif"):
        with tempfile.TemporaryDirectory() as tmp:
            jpg = Path(tmp) / "photo.jpg"
            subprocess.run(["sips", "-s", "format", "jpeg", str(source), "--out", str(jpg)],
                           check=True, stdout=subprocess.DEVNULL)
            clean_copy(jpg, target)
    else:
        clean_copy(source, target)
    print(f"Saved photos/{target.name}, no hidden data. Now add it to journal.html.")


if __name__ == "__main__":
    main(sys.argv)
