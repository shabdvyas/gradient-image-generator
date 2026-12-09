# Gradient Image Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Stdlib Only](https://img.shields.io/badge/Dependencies-None%20(stdlib%20only)-orange)

Generate horizontal, vertical, diagonal, and radial gradient images in PPM or PNG format.

## Features

- 100% Python standard library — no PIL, no external dependencies
- Works with real image files (PPM/PNG/BMP as applicable)
- Simple command-line interface with `--help`
- Built-in `--demo` mode that generates a sample image, so you can try it with no files

## How to Run

```bash
python3 gradient_image_generator.py --demo
```

Or on your own image:

```bash
python3 gradient_image_generator.py out.png --format png --type radial --from #ff8800 --to #0044ff --size 200x200
```

See all options with:

```bash
python3 gradient_image_generator.py --help
```

## Example Output

```
Gradient (radial, #ff8800 -> #0044ff) 200x200 -> out.png (png)
Corner pixels: top-left (255, 136, 0), bottom-right (0, 68, 255)
```

## Author

**Shabd Vyas** — Junior AI Engineer | [github.com/shabdvyas](https://github.com/shabdvyas)
