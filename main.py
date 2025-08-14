import os
from PIL import Image

# --------- USER SETTINGS (customize as you like!) ---------
INPUT_FOLDER = "input_images"
OUTPUT_FOLDER = "output_images"
OUTPUT_SIZE = (256, 256)         # Change as needed (width, height)
OUTPUT_FORMAT = "PNG"            # "JPEG", "PNG" etc.
# ----------------------------------------------------------

def supported_file(filename):
    image_ext = (".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff")
    return filename.lower().endswith(image_ext)

os.makedirs(OUTPUT_FOLDER, exist_ok=True)
files = [f for f in os.listdir(INPUT_FOLDER) if supported_file(f)]

print(f"Found {len(files)} images in '{INPUT_FOLDER}'. Starting resize...")

for img_name in files:
    in_path = os.path.join(INPUT_FOLDER, img_name)
    name, _ = os.path.splitext(img_name)
    out_filename = f"{name}_resized.{OUTPUT_FORMAT.lower()}"
    out_path = os.path.join(OUTPUT_FOLDER, out_filename)
    try:
        with Image.open(in_path) as img:
            img = img.convert('RGB') if OUTPUT_FORMAT.upper() == "JPEG" else img.convert('RGBA')
            img = img.resize(OUTPUT_SIZE, Image.LANCZOS)
            img.save(out_path, format=OUTPUT_FORMAT)
            print(f"✅ {img_name} ➞ {out_filename}")
    except Exception as e:
        print(f"❌ Could not process '{img_name}': {e}")

print(f"\nAll done! Resized images saved in '{OUTPUT_FOLDER}'.")
