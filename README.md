# asciipy-cli

A CLI tool that generates ASCII art from images.

## Installation

Install the tool by running:

```sh
pip install asciipy
```

## Usage

- Syntax

```sh
asciipy --width <width> --revert <image-file>
```

- Examples:

```sh
asciipy --width 80 --revert photo.jpg
```

## Building the Package

1. Install the official build tool:

```sh
pip install build
```

2. Build the distribution files (creates a `dist/` folder):

```sh
python -m build
```

## License

This project is licensed under the terms of the MIT license, see [LICENSE] file for details.
