import os
from quality_assessment import quality_gate

IMAGE_FOLDERS = [
    "images/good",
    "images/blurry",
    "images/dark",
    "images/glare"
]

print("=" * 80)
print("FINGERPRINT QUALITY ASSESSMENT RESULTS")
print("=" * 80)

for folder in IMAGE_FOLDERS:

    print(f"\nFolder: {folder}")

    if not os.path.exists(folder):
        print("Folder not found!")
        continue

    image_files = [
        f for f in os.listdir(folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    if not image_files:
        print("No images found.")
        continue

    for image_name in image_files:

        image_path = os.path.join(folder, image_name)

        result = quality_gate(image_path)

        print("-" * 60)
        print(f"Image           : {image_name}")
        print(f"Composite Score : {result['composite_score']}")
        print(f"Passed          : {result['passed']}")
        print(f"Blur Score      : {result['blur']['blur_score']}")
        print(f"Brightness      : {result['brightness']['brightness']}")
        print(f"Glare Fraction  : {result['glare']['glare_fraction']}")
        print(f"ROI Fraction    : {result['roi']['roi_fraction']}")
        print(f"Ridge Score     : {result['ridge']['ridge_score']}")
        print(f"Guidance        : {result['guidance']}")