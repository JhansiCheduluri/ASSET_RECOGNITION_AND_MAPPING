from ultralytics import YOLO
from collections import Counter
import pandas as pd
import os

# Load trained model
model = YOLO(
    r"C:\Users\dell\Downloads\street_vendor_project\runs\detect\train2\weights\best.pt"
)

# District dataset location
DISTRICT_DATASET = r"C:\Users\dell\Downloads\street_vendor_project\district_dataset"

results_list = []

# Process every district
for district in os.listdir(DISTRICT_DATASET):

    district_path = os.path.join(DISTRICT_DATASET, district)

    # Skip non-folders (like districts.csv)
    if not os.path.isdir(district_path):
        continue

    print(f"\nProcessing {district}...")

    counts = Counter()

    # Process every image in district
    for image in os.listdir(district_path):

        if image.lower().endswith((".jpg", ".jpeg", ".png")):

            image_path = os.path.join(district_path, image)

            try:
                results = model(image_path, verbose=False)

                for result in results:
                    for box in result.boxes:

                        cls_id = int(box.cls)
                        class_name = model.names[cls_id]

                        counts[class_name] += 1

            except Exception as e:
                print(f"Error: {image} -> {e}")

    total = sum(counts.values())

    print(f"Total Vendors: {total}")

    results_list.append({
        "district": district,
        "cloth_vendor": counts["cloth_vendor"],
        "flower_vendor": counts["flower_vendor"],
        "fruit_vendor": counts["fruit_vendor"],
        "tyre_shop": counts["tyre_shop"],
        "vegtable_vendor": counts["vegtable_vendor"],
        "total_vendors": total
    })

# Save results
df = pd.DataFrame(results_list)

df.to_csv("district_results.csv", index=False)

print("\nSaved district_results.csv")