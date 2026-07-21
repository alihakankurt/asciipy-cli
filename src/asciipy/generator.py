import pathlib

from PIL import Image


def generate_ascii_art(filePath: pathlib.Path) -> str:
    with Image.open(filePath) as image:
        return f"{image.filename}: {image.width}x{image.height}"
