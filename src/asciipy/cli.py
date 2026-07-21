import argparse
import os
import pathlib

from asciipy.generator import generate_ascii_art


def check_image_file(arg: str) -> pathlib.Path:
    if not os.path.exists(arg):
        raise argparse.ArgumentTypeError("Image file does not exist")

    supported_formats = (".png", ".jpg", ".jpeg", ".bmp", ".webp")
    if not arg.lower().endswith(supported_formats):
        raise argparse.ArgumentTypeError("Unsupported image format")

    return pathlib.Path(arg)


def main():
    parser = argparse.ArgumentParser(__name__)

    parser.add_argument(
        "filepath",
        type=check_image_file,
        help="Path to the image file to generate ASCII art for",
    )

    args = parser.parse_args()

    ascii_art: str = generate_ascii_art(args.filepath)
    print(ascii_art)


if __name__ == "__main__":
    main()
