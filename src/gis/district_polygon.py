import json
import random
import pandas as pd
from shapely.geometry import Point, shape

# -----------------------------
# LOAD FILES
# -----------------------------

with open("ap_districts.geojson", "r", encoding="utf-8") as f:
    geojson = json.load(f)

district_results = pd.read_csv("district_results.csv")

# -----------------------------
# DISTRICT NAME MAPPING
# -----------------------------

district_mapping = {
    "AlluriSitharama Raju District": "Alluri_Sitharama_Raju",
    "Ananthapuram": "Anantapur",
    "Annamayya District": "Annamayya",
    "East Godavari": "East_Godavari",
    "KonaSeema": "Konaseema",
    "Manyam District": "Parvathipuram_Manyam",
    "NTR District": "NTR",
    "Sri Balaji Dist.": "Tirupati",
    "Sri Satyasai District": "Sri_Sathya_Sai",
    "West Godavari": "West_Godavari",
    "YSR Kadapa": "YSR_Kadapa",
    "sri potti sriramulu Nellore": "SPSR_Nellore"
}

# -----------------------------
# EXTRACT DISTRICT POLYGONS
# -----------------------------

district_polygons = {}

for feature in geojson["features"]:

    geo_name = feature["properties"]["NAME"]

    csv_name = district_mapping.get(
        geo_name,
        geo_name
    )

    polygon = shape(feature["geometry"])

    district_polygons[csv_name] = polygon

# -----------------------------
# GENERATE VENDOR LOCATIONS
# -----------------------------

vendor_locations = []

for _, row in district_results.iterrows():

    district = row["district"]

    polygon = district_polygons[district]

    vendor_types = {
        "fruit_vendor": row["fruit_vendor"],
        "vegtable_vendor": row["vegtable_vendor"],
        "flower_vendor": row["flower_vendor"],
        "cloth_vendor": row["cloth_vendor"],
        "tyre_shop": row["tyre_shop"]
    }

    print(f"Generating {district}...")

    minx, miny, maxx, maxy = polygon.bounds

    for vendor_type, count in vendor_types.items():

        for _ in range(count):

            while True:

                lon = random.uniform(minx, maxx)
                lat = random.uniform(miny, maxy)

                point = Point(lon, lat)

                if polygon.contains(point):

                    vendor_locations.append({
                        "district": district,
                        "vendor_type": vendor_type,
                        "latitude": lat,
                        "longitude": lon
                    })

                    break

# -----------------------------
# SAVE CSV
# -----------------------------

vendor_df = pd.DataFrame(vendor_locations)

vendor_df.to_csv(
    "vendor_locations.csv",
    index=False
)

print("\nvendor_locations.csv generated successfully!")