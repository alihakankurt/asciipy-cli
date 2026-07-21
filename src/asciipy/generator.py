import pathlib

from PIL import Image

ASCII_PALETTE_3 = " .@"
ASCII_PALETTE_5 = " -.#@"
ASCII_PALETTE_10 = " .:-=+*#%@"
ASCII_PALETTE_70 = " .'`\"^,:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkha*#MW&8%B@$"


def get_ascii_palette(width: int, invert: bool) -> str:
    palette: str = ""

    if width < 15:
        palette = ASCII_PALETTE_3
    elif width < 30:
        palette = ASCII_PALETTE_5
    elif width < 70:
        palette = ASCII_PALETTE_10
    else:
        palette = ASCII_PALETTE_70

    return palette[::-1] if invert else palette


def generate_ascii_art(filepath: pathlib.Path, width: int, invert: bool) -> str:
    image = Image.open(filepath)

    aspect_ratio: float = image.height / image.width
    height: int = int(width * aspect_ratio * 0.50)

    luma = image.resize((width, height)).convert("L")

    palette: str = get_ascii_palette(width, invert)
    palette_len: int = len(palette)

    ascii_lines: list[str] = []
    for y in range(height):
        ascii_line: list[str] = []
        for x in range(width):
            value = luma.getpixel((x, y))
            assert isinstance(value, (int, float)), "Pixel value must be a number"
            idx = int(value * (palette_len - 1) / 255)
            ascii_line.append(palette[idx])

        ascii_lines.append("".join(ascii_line).rstrip())

    ascii_art = "\n".join(ascii_lines)
    return ascii_art
