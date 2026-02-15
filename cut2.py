from PIL import Image

def cut_image_into_grid(image_path, rows, cols, output_prefix="output_image", crop_pixels=5):
    """
    Cuts an image into a grid, then crops a fixed number of pixels from 
    every side of each resulting sub-image to remove borders.

    Args:
        image_path (str): Path to the input image.
        rows (int): Number of rows in the grid.
        cols (int): Number of columns in the grid.
        output_prefix (str): Prefix for the saved output image filenames.
        crop_pixels (int): Number of pixels to cut from each side of the sub-images.
    """
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        print(f"Error: Image not found at {image_path}")
        return

    img_width, img_height = img.size
    
    # Calculate the size of each grid cell
    cell_width = img_width // cols
    cell_height = img_height // rows

    for r in range(rows):
        for c in range(cols):
            # 1. Coordinates for the grid cut
            left = c * cell_width
            top = r * cell_height
            right = (c + 1) * cell_width
            bottom = (r + 1) * cell_height

            grid_box = (left, top, right, bottom)
            
            # 2. Crop the grid cell first
            cell_img = img.crop(grid_box)
            
            # 3. Crop 'crop_pixels' from every side of the cell
            # Current size of the cell
            c_w, c_h = cell_img.size
            
            # Ensure the image is big enough to crop
            if c_w > 2 * crop_pixels and c_h > 2 * crop_pixels:
                inner_box = (crop_pixels, crop_pixels, c_w - crop_pixels, c_h - crop_pixels)
                final_img = cell_img.crop(inner_box)
            else:
                print(f"Warning: Cell ({r},{c}) is too small to crop {crop_pixels}px. Saving original cell.")
                final_img = cell_img

            # 4. Save
            output_filename = f"{output_prefix}_{r*cols + c + 1}.png"
            final_img.save(output_filename)
            print(f"Saved {output_filename}")

if __name__ == "__main__":
    input_image_path = "advent.jpg"  # Changed to match your uploaded file name
    num_rows = 4
    num_cols = 6
    pixels_to_cut = 5 # Amount of pixels to remove from each side
    
    cut_image_into_grid(input_image_path, num_rows, num_cols, crop_pixels=pixels_to_cut)

