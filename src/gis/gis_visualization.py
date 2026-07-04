import folium
import pandas as pd
import json

# -----------------------------
# LOAD FILES
# -----------------------------
from folium.plugins import MarkerCluster
district_results = pd.read_csv("district_results.csv")
vendor_locations = pd.read_csv("vendor_locations.csv")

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
# MAP
# -----------------------------

ap_map = folium.Map(
    location=[15.9129, 79.7400],
    zoom_start=7,
    tiles="CartoDB positron"
)
# -----------------------------
# DISTRICT COLOR FUNCTION
# -----------------------------

def get_district_color(total_vendors):

    if total_vendors >= 55:
        return "#C62828"     # Red

    elif total_vendors >= 40:
        return "#E9FD07"     # yellow

    else:
        return "#43A047"     # Green
# -----------------------------
# LOAD GEOJSON
# -----------------------------

with open("ap_districts.geojson", "r", encoding="utf-8") as f:
    geojson_data = json.load(f)

# -----------------------------
# DISTRICT POLYGONS
# -----------------------------

for feature in geojson_data["features"]:

    geo_name = feature["properties"]["NAME"]

    csv_name = district_mapping.get(
        geo_name,
        geo_name
    )

    district_row = district_results[
        district_results["district"] == csv_name
    ]

    if len(district_row) > 0:

        district_row = district_row.iloc[0]

        district_color = get_district_color(
            district_row["total_vendors"]
        )

        popup_html = f"""
        <div style='font-size:14px;'>

        <h3>🏛 {csv_name}</h3>

        <b>📊 Total Vendors:</b>
        {district_row['total_vendors']}

        <br><br>

        <b>F - Fruit Vendors:
        {district_row['fruit_vendor']}<br>

        <b>V - Vegetable Vendors:
        {district_row['vegtable_vendor']}<br>

        <b>FL - Flower Vendors:
        {district_row['flower_vendor']}<br>
        
        <b>C - Cloth Vendors:
        {district_row['cloth_vendor']}<br>

        <b>T - Tyre Shops:
        {district_row['tyre_shop']}

        </div>
        """

    else:

        district_color = "#CCCCCC"

        popup_html = f"<h3>{geo_name}</h3>"

    folium.GeoJson(
        feature,

        style_function=lambda x,
        color=district_color: {

            "fillColor": color,
            "color": "black",
            "weight": 2,
            "fillOpacity": 0.85

        },

        tooltip=csv_name,

        popup=folium.Popup(
            popup_html,
            max_width=300
        )

    ).add_to(ap_map)
# -----------------------------
# DISTRICT LAYERS
# -----------------------------

district_layers = {}
district_clusters = {}

for district in vendor_locations["district"].unique():

    district_layers[district] = folium.FeatureGroup(
        name=district,
        show=False
    )

    district_clusters[district] = MarkerCluster()

    district_clusters[district].add_to(
        district_layers[district]
    )
# -----------------------------
# VENDOR MARKERS
# -----------------------------

icon_map = {
    "fruit_vendor": "F",
    "vegtable_vendor": "V",
    "flower_vendor": "FL",
    "cloth_vendor": "C",
    "tyre_shop": "T"
}

icon_colors = {
    "fruit_vendor": "#2196F3",
    "vegtable_vendor": "#4CAF50",
    "flower_vendor": "#9C27B0",
    "cloth_vendor": "#FF9800",
    "tyre_shop": "#424242"
}

for _, row in vendor_locations.iterrows():

    district = row["district"]
    vendor_type = row["vendor_type"]

    popup = f"""
<div style="font-size:14px;">

<h4>{vendor_type}</h4>

<b>District:</b> {district}<br>

<b>Latitude:</b> {row['latitude']:.6f}<br>

<b>Longitude:</b> {row['longitude']:.6f}

</div>
"""

    folium.Marker(
        location=[row["latitude"], row["longitude"]],

        popup=popup,

        icon=folium.DivIcon(
            html=f"""
            <div style="
            width:28px;
            height:28px;
            border-radius:8px;
            background:{icon_colors[vendor_type]};
            color:white;
            text-align:center;
            line-height:28px;
            font-size:11px;
            font-weight:bold;
            border:2px solid white;
            box-shadow:0 2px 6px rgba(0,0,0,0.4);
            ">
            {icon_map[vendor_type]}
            </div>
            """
        )

    ).add_to(
        district_clusters[district]
    )
# -----------------------------
# ADD LAYERS
# -----------------------------

for layer in district_layers.values():
    layer.add_to(ap_map)

# -----------------------------
# LAYER CONTROL
# -----------------------------

folium.LayerControl().add_to(ap_map)

density_legend = """
<div style="
position: fixed;
top: 320px;
left:40px;
width: 280px;
background: white;
border-radius: 12px;
box-shadow: 0 4px 12px rgba(0,0,0,0.3);
padding: 12px;
z-index:9999;
font-size:14px;
font-family:Arial;
">

<h4 style="
font-size:14px;
font-weight:700;
color:#222;
margin:0 0 12px 0;
">
📊 District Density
</h4>

🔴 High Density<br>
🟡 Medium Density<br>
🟢 Low Density

</div>
"""

vendor_legend = """
<div style="
position: fixed;
top: 460px;
left: 40px;
width: 280px;
background: white;
border-radius: 12px;
box-shadow: 0 4px 12px rgba(0,0,0,0.3);
padding: 12px;
z-index:9999;
font-size:14px;
font-family:Arial;
">

<h4 style="
font-size:14px;
font-weight:700;
color:#222;
margin:0 0 12px 0;
">
🏪 Vendor Types
</h4>

🟦 F - Fruit Vendor<br>
🟩 V - Vegetable Vendor<br>
🟪 FL - Flower Vendor<br>
🟧 C - Cloth Vendor<br>
⬛ T - Tyre Shop

</div>
"""
# -----------------------------
# SAVE
# -----------------------------
ap_map.get_root().html.add_child(
    folium.Element(density_legend)
)

ap_map.get_root().html.add_child(
    folium.Element(vendor_legend)
)
ap_map.save("district_vendor_map.html")

print("district_vendor_map.html created successfully!")