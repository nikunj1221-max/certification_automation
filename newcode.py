import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

def generate_certificates_centered(
    template_path: str,
    csv_path: str,
    output_folder: str,
    name_column: str = "Name",
    font_path: str = "arialbd.ttf",
    font_size: int = 60,
    text_color: tuple = (0, 0, 0),
    text_y: int = 450
):
    """
    Generate certificates for each name in the CSV, centering the name horizontally on the template.

    :param template_path: Path to the certificate template image or PDF file.
    :param csv_path: Path to the CSV file containing the names.
    :param output_folder: Folder path where generated certificates will be saved.
    :param name_column: Column header in CSV that contains the names.
    :param font_path: Path to a .ttf font file (bold).
    :param font_size: Font size for the name.
    :param text_color: RGB tuple for the text color.
    :param text_y: Fixed y-coordinate (vertical position) for the name’s baseline/anchor.
    """
    # Read names from CSV
    df = pd.read_csv(csv_path)
    names = df[name_column].dropna().tolist()
    if not names:
        raise ValueError(f"No names found in column '{name_column}' of CSV: {csv_path}")

    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)

    # Load the base template image
    # If it's a PDF, Pillow will only load the first page by default — for multi-page consider converting to image first.
    base_image = Image.open(template_path).convert("RGB")
    W, H = base_image.size

    print(f"Template size: width={W}, height={H}")

    # Loop through each name
    for name in names:
        img = base_image.copy()
        draw = ImageDraw.Draw(img)

        # Load font
        try:
            font = ImageFont.truetype(font_path, font_size)
        except IOError:
            print(f"Warning: Could not load font at {font_path}. Using default font.")
            font = ImageFont.load_default()

        # Get size of the text block
        try:
            bbox = draw.textbbox((0,0), name, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
        except AttributeError:
            # Older Pillow versions may not have textbbox
            text_width, text_height = draw.textsize(name, font=font)

        # Compute x coordinate for horizontal center
        text_x = W // 2

        # Using anchor='mm' so that (text_x, text_y) is the center of the text
        draw.text((text_x, text_y), name, fill=text_color, font=font, anchor="mm")

        # Make a filename safe version of the name
        safe_name = "".join(c for c in name if c.isalnum() or c in (" ", "_", "-")).rstrip()
        output_path = os.path.join(output_folder, f"certificate_{safe_name}.png")

        # Save image
        img.save(output_path, "PNG")
        print(f"Generated certificate for: '{name}' → {output_path}")

    print(f"All done! {len(names)} certificates saved in folder: '{output_folder}'")

if __name__ == "__main__":
    # === Adjust paths & parameters below ===
    TEMPLATE_PATH = "GDGINDORE.jpg"  # your uploaded template path
    CSV_PATH = "gdgwrk.csv"                                   # your input CSV file path
    OUTPUT_FOLDER = "generated_certificates"                  # where to save results
    NAME_COLUMN = "Name"                                      # the header in your CSV
    FONT_PATH = "arialbd.ttf"                                 # ensure this font file is in working dir or provide full path
    FONT_SIZE = 60                                            # adjust so text fits nicely
    TEXT_COLOR = (0, 0, 0)                                    # black color
    TEXT_Y = 630                                             # adjust vertical placement as needed

    generate_certificates_centered(
        template_path=TEMPLATE_PATH,
        csv_path=CSV_PATH,
        output_folder=OUTPUT_FOLDER,
        name_column=NAME_COLUMN,
        font_path=FONT_PATH,
        font_size=FONT_SIZE,
        text_color=TEXT_COLOR,
        text_y=TEXT_Y
    )
