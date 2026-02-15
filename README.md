# Advent Calendar Image Cutter

Tools to process and organize advent calendar image tiles.

## Features

- Cut an advent calendar image (`advent.jpg`) into 24 individual day tiles.
- Automatically rename tiles based on their content (e.g., `01_star.png`).
- Organize tiles into an `images/` directory.

## Usage

### 1. Cut the image
```bash
uv run cut2.py
```
Requires `advent.jpg` in the project root.

### 2. Output
The images are stored in the `images/` directory with descriptive names:
- `01_star.png`
- `02_bauble.png`
- ...
- `24_santa.png`

## Scripts

- `cut.py` - Basic grid cutter (4x6)
- `cut2.py` - Grid cutter with border cropping (5px from each side)
- `main.py` - Core logic or alternative entry point.