import pandas as pd
import random

# -------------------------
# DISTRICT CENTERS
# -------------------------

district_coords = {
    "Alluri_Sitharama_Raju": (17.7200, 81.5200),
    "Anakapalli": (17.6900, 83.0100),
    "Anantapur": (14.6819, 77.6006),
    "Annamayya": (13.8000, 79.1000),
    "Bapatla": (15.9042, 80.4675),
    "Chittoor": (13.2172, 79.1003),
    "East_Godavari": (16.9891, 81.7787),
    "Eluru": (16.7107, 81.0952),
    "Guntur": (16.3067, 80.4365),
    "Kakinada": (16.9891, 82.2475),
    "Konaseema": (16.6000, 82.0000),
    "Krishna": (16.2000, 81.0000),
    "Kurnool": (15.8281, 78.0373),
    "Nandyal": (15.4779, 78.4836),
    "NTR": (16.5062, 80.6480),
    "Palnadu": (16.3000, 79.7000),
    "Parvathipuram_Manyam": (18.7800, 83.4200),
    "Prakasam": (15.5000, 80.0500),
    "SPSR_Nellore": (14.4426, 79.9865),
    "Sri_Sathya_Sai": (14.1670, 77.8110),
    "Srikakulam": (18.2969, 83.8960),
    "Tirupati": (13.6288, 79.4192),
    "Visakhapatnam": (17.6868, 83.2185),
    "Vizianagaram": (18.1067, 83.3956),
    "West_Godavari": (16.7107, 81.0952),
    "YSR_Kadapa": (14.4673, 78.8242)
}

# -------------------------
# LOAD DISTRICT RESULTS
# -------------------------

df = pd.read_csv("district_results.csv")

vendor_locations = []

# -------------------------
# GENERATE VENDOR LOCATIONS
# -------------------------

for _, row in df.iterrows():

    district = row["district"]

    center_lat, center_lon = district_coords[district]

    vendor_types = {
        "fruit_vendor": row["fruit_vendor"],
        "vegtable_vendor": row["vegtable_vendor"],
        "flower_vendor": row["flower_vendor"],
        "cloth_vendor": row["cloth_vendor"],
        "tyre_shop": row["tyre_shop"]
    }

    for vendor_type, count in vendor_types.items():

        for i in range(count):

            # Random location around district center

            latitude = center_lat + random.uniform(-0.25, 0.25)

            longitude = center_lon + random.uniform(-0.25, 0.25)

            vendor_locations.append({
                "district": district,
                "vendor_type": vendor_type,
                "latitude": latitude,
                "longitude": longitude
            })

# -------------------------
# SAVE CSV
# -------------------------

vendor_df = pd.DataFrame(vendor_locations)

vendor_df.to_csv(
    "vendor_locations.csv",
    index=False
)

print("vendor_locations.csv created successfully!")