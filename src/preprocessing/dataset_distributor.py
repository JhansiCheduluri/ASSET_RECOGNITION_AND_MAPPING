import os
import shutil
import random

# Your current image folders
SOURCE_FOLDER = r"C:\Users\dell\Downloads\street_vendor_project\images"

# New district dataset
DEST_FOLDER = r"C:\Users\dell\Downloads\district_dataset"

districts = [
    "Alluri_Sitharama_Raju",
    "Anakapalli",
    "Anantapur",
    "Annamayya",
    "Bapatla",
    "Chittoor",
    "Konaseema",
    "East_Godavari",
    "Eluru",
    "Guntur",
    "Kakinada",
    "Krishna",
    "Kurnool",
    "Nandyal",
    "NTR",
    "Palnadu",
    "Parvathipuram_Manyam",
    "Prakasam",
    "SPSR_Nellore",
    "Sri_Sathya_Sai",
    "Srikakulam",
    "Tirupati",
    "Visakhapatnam",
    "Vizianagaram",
    "West_Godavari",
    "YSR_Kadapa"
]

for district in districts:
    os.makedirs(os.path.join(DEST_FOLDER, district), exist_ok=True)

# Collect all images
all_images = []

for root, dirs, files in os.walk(SOURCE_FOLDER):
    for file in files:
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            all_images.append(os.path.join(root, file))

print(f"Found {len(all_images)} images")

# Shuffle images randomly
random.shuffle(all_images)

# Distribute images
for i, image_path in enumerate(all_images):
    district = districts[i % len(districts)]

    class_name = os.path.basename(os.path.dirname(image_path))

    filename = f"{class_name}_{os.path.basename(image_path)}" 

    destination = os.path.join(
        DEST_FOLDER,
        district,
        filename
    )

    shutil.copy2(image_path, destination)

print("Distribution completed!")