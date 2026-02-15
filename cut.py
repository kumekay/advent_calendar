from PIL import Image

def cut_image_into_grid(image_path, rows, cols, output_prefix="output_image"):
    """
    Cuts an image into a grid of smaller images and saves them individually.

    Args:
        image_path (str): Path to the input image.
        rows (int): Number of rows in the grid.
        cols (int): Number of columns in the grid.
        output_prefix (str): Prefix for the saved output image filenames.
    """
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        print(f"Error: Image not found at {image_path}")
        return

    img_width, img_height = img.size
    
    # Calculate the size of each cell
    cell_width = img_width // cols
    cell_height = img_height // rows

    for r in range(rows):
        for c in range(cols):
            left = c * cell_width
            top = r * cell_height
            right = (c + 1) * cell_width
            bottom = (r + 1) * cell_height

            # Define the bounding box for the current cell
            box = (left, top, right, bottom)
            
            # Crop the image
            cropped_img = img.crop(box)

            # Define output filename
            output_filename = f"{output_prefix}_{r*cols + c + 1}.png"
            cropped_img.save(output_filename)
            print(f"Saved {output_filename}")

if __name__ == "__main__":
    input_image_path = "advent.jpg"  # Make sure your image is named image.png or change this
    num_rows = 4
    num_cols = 6
    cut_image_into_grid(input_image_path, num_rows, num_cols)
