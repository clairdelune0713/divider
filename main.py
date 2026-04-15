from PIL import Image, ImageOps

def slice_and_merge(input_path, output_path):
    # Load the image
    img = Image.open(input_path)
    width, height = img.size
    
    # Define the border thickness (1/8 of original width)
    border = width // 2
    
    # Calculate dimensions of the 4 quadrants
    # We floor the division to ensure integer coordinates
    mid_x, mid_y = width // 2, height // 2
    
    # 1. Slice the image into 4 quadrants
    top_left = img.crop((0, 0, mid_x, mid_y))
    top_right = img.crop((mid_x, 0, width, mid_y))
    bottom_left = img.crop((0, mid_y, mid_x, height))
    bottom_right = img.crop((mid_x, mid_y, width, height))
    
    # 2. Create a new white canvas
    # The final width = original width + the border in the middle
    # The final height = original height + the border in the middle
    new_size = (width + border, height + border)
    canvas = Image.new("RGB", new_size, "white")
    
    # 3. Paste quadrants onto the canvas
    # Top-left stays at (0,0)
    canvas.paste(top_left, (0, 0))
    
    # Top-right moves right by (half-width + border)
    canvas.paste(top_right, (mid_x + border, 0))
    
    # Bottom-left moves down by (half-height + border)
    canvas.paste(bottom_left, (0, mid_y + border))
    
    # Bottom-right moves both right and down
    canvas.paste(bottom_right, (mid_x + border, mid_y + border))
    
    # Save the result
    canvas.save(output_path)
    print(f"Image successfully saved to {output_path}")

# Usage
if __name__ == "__main__":
    # Replace 'input.jpg' with your filename
    slice_and_merge("cousin-sean.jpg", "merged_output.jpg")
