# Advent Calendar Image Cutter

Cut an advent calendar image into 24 individual day tiles.

## Usage

```bash
uv run cut2.py
```

Requires `advent.jpg` in the project root. Outputs `output_image_1.png` through `output_image_24.png`.

## Scripts

- `cut.py` - Basic grid cutter (4x6)
- `cut2.py` - Grid cutter with border cropping (5px from each side)
