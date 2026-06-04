import os
import random
from PIL import Image, ImageDraw


def generate_fruit_dataset():
    """Generates a sample dataset of mango and apple images using Pillow."""
    base_dir = os.path.join('static', 'dataset')
    classes = ['apple', 'mango']

    for cls in classes:
        os.makedirs(os.path.join(base_dir, cls), exist_ok=True)

    print("Generating synthetic fruit dataset...")

    for i in range(120):
        size_img = (64, 64)
        bg_color = (30, 30, 30)
        center_x = random.randint(22, 42)
        center_y = random.randint(22, 42)
        width = random.randint(18, 26)
        height = random.randint(20, 30)
        tilt = random.randint(-10, 10)

        # Apple image
        img_apple = Image.new('RGB', size_img, bg_color)
        draw_a = ImageDraw.Draw(img_apple)
        bbox_a = [
            (center_x - width // 2, center_y - height // 2),
            (center_x + width // 2, center_y + height // 2),
        ]
        draw_a.ellipse(bbox_a, fill=(220, 20, 60))
        draw_a.rectangle([(center_x - 3, center_y - height // 2 - 8), (center_x + 3, center_y - height // 2)], fill=(101, 67, 33))
        draw_a.polygon([
            (center_x + width // 2 - 4, center_y - height // 2 - 5),
            (center_x + width // 2 + 8, center_y - height // 2 - 14),
            (center_x + width // 2 + 5, center_y - height // 2 - 8)
        ], fill=(34, 139, 34))
        img_apple.save(os.path.join(base_dir, 'apple', f'apple_{i}.png'))

        # Mango image
        img_mango = Image.new('RGB', size_img, bg_color)
        draw_m = ImageDraw.Draw(img_mango)
        bbox_m = [
            (center_x - width // 2, center_y - height // 2),
            (center_x + width // 2, center_y + height // 2),
        ]
        draw_m.ellipse(bbox_m, fill=(255, 165, 0))
        draw_m.rectangle([(center_x + width // 2 - 6, center_y - height // 2 - 8), (center_x + width // 2 - 2, center_y - height // 2)], fill=(101, 67, 33))
        img_mango.save(os.path.join(base_dir, 'mango', f'mango_{i}.png'))

    print(f"Fruit dataset generated successfully in {base_dir}")


if __name__ == "__main__":
    generate_fruit_dataset()
