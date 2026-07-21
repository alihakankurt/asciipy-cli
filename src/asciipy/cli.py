import argparse
import os
import pathlib

from asciipy.generator import generate_ascii_art
from asciipy.info import get_package_info


def check_image_file(arg: str) -> pathlib.Path:
    if not os.path.exists(arg):
        raise argparse.ArgumentTypeError("Image file does not exist")

    supported_formats = (".png", ".jpg", ".jpeg", ".bmp", ".webp")
    if not arg.lower().endswith(supported_formats):
        raise argparse.ArgumentTypeError("Unsupported image format")

    return pathlib.Path(arg)


def check_width(arg: str) -> int:
    try:
        value = int(arg)
        if value < 8:
            raise argparse.ArgumentTypeError("Width must be greater than or equal to 8")
    except ValueError:
        raise argparse.ArgumentTypeError("Width must be a number")

    return value


def main():
    parser = argparse.ArgumentParser(
        prog="asciipy",
        description="a CLI tool that generates ASCII art from images",
        epilog="""
Examples:
    asciipy image.png --width 80
    asciipy photo.jpg --invert

Created by @alihakankurt
""",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )

    parser.add_argument(
        "--info",
        action="store_true",
        default=False,
        help="Show the project information",
    )

    parser.add_argument(
        "filepath",
        type=check_image_file,
        help="Path to the image file to generate ASCII art for",
    )

    parser.add_argument(
        "-w",
        "--width",
        type=check_width,
        default=120,
        help="Target width of the ASCII art",
    )

    parser.add_argument(
        "--invert",
        action="store_true",
        default=False,
        help="Whether to invert the pixel values",
    )

    args = parser.parse_args()

    if args.info:
        print(get_package_info())
    else:
        ascii_art: str = generate_ascii_art(args.filepath, args.width, args.invert)
        print(ascii_art)


if __name__ == "__main__":
    main()
