import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
# something nice isntoo be added soon

# letsgoo
def generate_certificates(
    template_path: str,
    csv_path: str,
    output_folder: str,
    name_column: str = "Name",
    font_path: str = "arial.ttf",
    font_size: int = 55,
    text_color: tuple = (0, 0, 0),
    text_xy: tuple = (200, 300)
):
    """
    Generate certificates for each name in the CSV, using the template image.

    :param template_path: Path to the certificate template image file.
    :param csv_path: Path to the CSV file containing names.
    :param output_folder: Folder path where generated certificates will be saved.
    :param name_column: Column header in CSV that contains the names.
    :param font_path: Path to a .ttf font file.
    :param font_size: Font size for the name text.
    :param text_color: Color (R, G, B) of the name text.
    :param text_xy: Coordinates (x, y) where the name should be written on the template.
    """
    # Read names from CSV
    df = pd.read_csv(csv_path)
    names = df[name_column].dropna().tolist()

    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)

    # Load the base template image once
    base_image = Image.open(template_path)

    # Loop through each name
    for name in names:
        # Copy template so original remains untouched
        img = base_image.copy()
        draw = ImageDraw.Draw(img)

        # Load font
        try:
            font = ImageFont.truetype(font_path, font_size)
        except IOError:
            print(f"Warning: Could not load font at {font_path}, using default font.")
            font = ImageFont.load_default()

        # Draw the name text
        draw.text(text_xy, name, fill=text_color, font=font)

        # Define output file path (could also include date/time or other fields)
        safe_name = "".join(c for c in name if c.isalnum() or c in (" ", "_", "-")).rstrip()
        output_path = os.path.join(output_folder, f"certificate_{safe_name}.png")

        # Save the certificate (you could save as PDF if you like)
        img.save(output_path)
        print(f"Generated certificate for: {name} → {output_path}")

    print(f"All done! Certificates saved in folder: {output_folder}")

if __name__ == "__main__":
    # Example usage — adjust the paths and parameters as needed
    generate_certificates(
        template_path="certificate_template.jpg",
        csv_path="names.csv",
        output_folder="generated_certificates",
        name_column="Name",
        font_path="arial.ttf",
        font_size=75,
        text_color=(0, 0, 0),
        text_xy=(690, 590)
    )
