from PIL import Image
import os

input_folder = "images"      # folder with your big images
output_folder = "optimized"  # output folder

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        # Resize (optional, e.g. max width 1920px)
        max_width = 1920
        if img.width > max_width:
            ratio = max_width / float(img.width)
            new_height = int(float(img.height) * ratio)
            img = img.resize((max_width, new_height), Image.LANCZOS)

        # Save as WebP (quality 80 is usually good)
        base, _ = os.path.splitext(filename)
        out_path = os.path.join(output_folder, f"{base}.webp")
        img.save(out_path, "WEBP", quality=80)

        print(f"Optimized: {filename} -> {out_path}")
