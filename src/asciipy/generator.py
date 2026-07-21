import pathlib

from PIL import Image

ASCII_CHARS = " .'`\"^,:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkha*#MW&8%B@$"
ASCII_CHARS_LEN = len(ASCII_CHARS)


def generate_ascii_art(filePath: pathlib.Path) -> str:
    image = Image.open(filePath)

    aspect_ratio: float = image.height / image.width
    # TODO: Move this target width as an argument
    width: int = 120
    height: int = int(width * aspect_ratio * 0.50)

    luma = image.resize((width, height)).convert("L")

    ascii_lines: list[str] = []
    for y in range(height):
        ascii_line: list[str] = []
        for x in range(width):
            value = luma.getpixel((x, y))
            assert isinstance(value, (int, float)), "Pixel value must be a number"
            idx = int(value * (ASCII_CHARS_LEN - 1) / 255)
            ascii_line.append(ASCII_CHARS[idx])

        ascii_lines.append("".join(ascii_line).rstrip())

    ascii_art = "\n".join(ascii_lines)
    return ascii_art
