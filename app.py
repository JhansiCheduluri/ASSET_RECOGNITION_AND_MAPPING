from ultralytics import YOLO
from PIL import Image
import tempfile
from collections import Counter

import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from st_aggrid import AgGrid

st.set_page_config(
    page_title="Street Vendor Analytics",
    page_icon="🏪",
    layout="wide"
)

st.markdown("""
<div style="
background: linear-gradient(90deg,#2563EB,#06B6D4);
padding:25px;
border-radius:15px;
text-align:center;
color:white;
">

<h1>🏪 Street Vendor Analytics System</h1>

<h4>
AI-Powered Vendor Detection & GIS Analytics
</h4>

<p>
📊 Dashboard | 🤖 YOLOv11 | 🗺 GIS Mapping | 🏙 Andhra Pradesh
</p>

</div>
""", unsafe_allow_html=True)

df = pd.read_csv("district_results.csv")

total_vendors = df["total_vendors"].sum()

top_district = df.loc[
    df["total_vendors"].idxmax(),
    "district"
]

top_count = df["total_vendors"].max()

avg_vendors = round(
    df["total_vendors"].mean(),
    2
)

vendor_totals = {
    "Fruit": df["fruit_vendor"].sum(),
    "Vegetable": df["vegtable_vendor"].sum(),
    "Flower": df["flower_vendor"].sum(),
    "Cloth": df["cloth_vendor"].sum(),
    "Tyre": df["tyre_shop"].sum()
}

top_vendor_type = max(
    vendor_totals,
    key=vendor_totals.get
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info(f"""
### 📊 Total Vendors

# {total_vendors}
""")

with c2:
    st.success(f"""
### 🏆 Top District

# {top_district}
""")

with c3:
    st.warning(f"""
### 🛒 Most Common Type

# {top_vendor_type}
""")

with c4:
    st.error(f"""
### 📈 Avg Vendors

# {avg_vendors}
""")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📊 Dashboard",
        "🗺 GIS Analytics",
        "🏙 District Explorer",
        "🤖 YOLO Detection"
    ]
)

with tab1:

    st.subheader(
        "📊 Vendor Analytics Dashboard"
    )

    left, right = st.columns(2)

    # -------------------------
    # DONUT CHART
    # -------------------------

    with left:

        pie_df = pd.DataFrame({
            "Vendor Type":[
                "Fruit Vendor",
                "Vegetable Vendor",
                "Flower Vendor",
                "Cloth Vendor",
                "Tyre Shop"
            ],
            "Count":[
                df["fruit_vendor"].sum(),
                df["vegtable_vendor"].sum(),
                df["flower_vendor"].sum(),
                df["cloth_vendor"].sum(),
                df["tyre_shop"].sum()
            ]
        })

        fig_pie = px.pie(
            pie_df,
            names="Vendor Type",
            values="Count",
            hole=0.6
        )

        fig_pie.update_layout(
            title="Vendor Type Distribution"
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    # -------------------------
    # DISTRICT RANKING
    # -------------------------

    with right:

        district_rank = df.sort_values(
            by="total_vendors",
            ascending=False
        )

        fig_bar = px.bar(
            district_rank,
            x="total_vendors",
            y="district",
            orientation="h",
            color="total_vendors",
            color_continuous_scale="Turbo"
        )

        fig_bar.update_layout(
            title="District Ranking"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    st.divider()

    st.subheader(
        "🏆 Top 10 Districts"
    )

    top10 = df.sort_values(
        "total_vendors",
        ascending=False
    ).head(10)

    st.dataframe(
        top10,
        use_container_width=True
    )

# =====================================
# TAB 2 - GIS ANALYTICS
# =====================================

with tab2:

    st.subheader(
        "🗺 Andhra Pradesh GIS Vendor Analytics"
    )

    st.info(
        "Interactive GIS Map showing district density, vendor distribution and geospatial analytics."
    )

    with open(
        "district_vendor_map.html",
        "r",
        encoding="utf-8"
    ) as f:

        map_html = f.read()

    components.html(
        map_html,
        height=850,
        scrolling=True
    )

    st.divider()

    # -------------------------
    # GIS SUMMARY
    # -------------------------

    st.subheader(
        "📍 GIS Summary"
    )

    g1, g2, g3 = st.columns(3)

    high_density = len(
        df[df["total_vendors"] >= 55]
    )

    medium_density = len(
        df[
            (df["total_vendors"] >= 40)
            &
            (df["total_vendors"] < 55)
        ]
    )

    low_density = len(
        df[df["total_vendors"] < 40]
    )

    with g1:
        st.success(
            f"🟢 Low Density Districts\n\n{low_density}"
        )

    with g2:
        st.warning(
            f"🟡 Medium Density Districts\n\n{medium_density}"
        )

    with g3:
        st.error(
            f"🔴 High Density Districts\n\n{high_density}"
        )

    st.divider()

    # -------------------------
    # DENSITY CHART
    # -------------------------

    density_df = pd.DataFrame({

        "Category":[
            "High Density",
            "Medium Density",
            "Low Density"
        ],

        "Count":[
            high_density,
            medium_density,
            low_density
        ]

    })

    fig_density = px.bar(
        density_df,
        x="Category",
        y="Count",
        color="Category",
        title="District Density Distribution"
    )

    st.plotly_chart(
        fig_density,
        use_container_width=True
    )

# =====================================
# TAB 3 - DISTRICT EXPLORER
# =====================================

with tab3:

    st.subheader(
        "🏙 District Explorer"
    )

    district = st.selectbox(
        "🔍 Search District",
        sorted(df["district"])
    )

    row = df[
        df["district"] == district
    ].iloc[0]

    st.divider()

    # -------------------------
    # DISTRICT KPI CARDS
    # -------------------------

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "🍎 Fruit Vendors",
            row["fruit_vendor"]
        )

        st.metric(
            "🥬 Vegetable Vendors",
            row["vegtable_vendor"]
        )

    with c2:
        st.metric(
            "🌸 Flower Vendors",
            row["flower_vendor"]
        )

        st.metric(
            "👕 Cloth Vendors",
            row["cloth_vendor"]
        )

    with c3:
        st.metric(
            "🛞 Tyre Shops",
            row["tyre_shop"]
        )

        st.metric(
            "📊 Total Vendors",
            row["total_vendors"]
        )

    # -------------------------
    # DENSITY STATUS
    # -------------------------

    if row["total_vendors"] >= 55:

        st.error(
            "🔴 High Density District"
        )

    elif row["total_vendors"] >= 40:

        st.warning(
            "🟡 Medium Density District"
        )

    else:

        st.success(
            "🟢 Low Density District"
        )

    st.divider()

    # -------------------------
    # DISTRICT VENDOR CHART
    # -------------------------

    chart_df = pd.DataFrame({

        "Vendor Type":[
            "Fruit",
            "Vegetable",
            "Flower",
            "Cloth",
            "Tyre"
        ],

        "Count":[
            row["fruit_vendor"],
            row["vegtable_vendor"],
            row["flower_vendor"],
            row["cloth_vendor"],
            row["tyre_shop"]
        ]

    })

    fig = px.bar(
        chart_df,
        x="Vendor Type",
        y="Count",
        color="Vendor Type",
        title=f"{district} Vendor Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -------------------------
    # DISTRICT DETAILS
    # -------------------------

    st.subheader(
        "📋 District Details"
    )

    district_df = pd.DataFrame({

        "Metric":[
            "Fruit Vendors",
            "Vegetable Vendors",
            "Flower Vendors",
            "Cloth Vendors",
            "Tyre Shops",
            "Total Vendors"
        ],

        "Value":[
            row["fruit_vendor"],
            row["vegtable_vendor"],
            row["flower_vendor"],
            row["cloth_vendor"],
            row["tyre_shop"],
            row["total_vendors"]
        ]

    })

    st.dataframe(
        district_df,
        use_container_width=True
    )    

# =====================================
# TAB 4 - YOLO DETECTION
# =====================================

with tab4:

    st.subheader(
        "🤖 YOLO Vendor Detection Center"
    )

    st.info(
        "Upload an image and run YOLOv11 vendor detection."
    )

    uploaded_file = st.file_uploader(
        "📤 Upload Vendor Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        # -------------------------
        # SAVE TEMP IMAGE
        # -------------------------

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".jpg"
        )

        image.save(temp_file.name)

        # -------------------------
        # LOAD MODEL
        # -------------------------

        model = YOLO(
            "runs/detect/train2/weights/best.pt"
        )

        # -------------------------
        # PREDICT
        # -------------------------

        with st.spinner(
            "Running YOLO Detection..."
        ):

            results = model.predict(
                temp_file.name,
                conf=0.25
            )

        annotated = results[0].plot()

        # -------------------------
        # SIDE-BY-SIDE IMAGES
        # -------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.image(
                image,
                caption="📷 Original Image",
                width=400
            )

        with col2:

            st.image(
                annotated,
                caption="🎯 Detection Result",
                channels="BGR",
                width=400
            )

        st.divider()

        # -------------------------
        # DETECTION COUNTS
        # -------------------------

        class_names = model.names

        detections = []

        confidence_data = []

        for box in results[0].boxes:

            cls = int(box.cls[0])

            conf = float(box.conf[0])

            detections.append(
                class_names[cls]
            )

            confidence_data.append({

                "Class":
                class_names[cls],

                "Confidence":
                round(conf * 100, 2)

            })

        counts = Counter(
            detections
        )

        st.subheader(
            "📊 Detection Summary"
        )

        if len(counts) == 0:

            st.warning(
                "No Vendors Detected"
            )

        else:

            cols = st.columns(
                len(counts)
            )

            for idx, (
                cls_name,
                count
            ) in enumerate(
                counts.items()
            ):

                with cols[idx]:

                    st.metric(
                        cls_name,
                        count
                    )

        st.divider()

        # -------------------------
        # TOTAL DETECTIONS
        # -------------------------

        st.success(
            f"✅ Total Objects Detected: {len(detections)}"
        )

        # -------------------------
        # CONFIDENCE TABLE
        # -------------------------

        if len(confidence_data) > 0:

            st.subheader(
                "📋 Detection Details"
            )

            confidence_df = pd.DataFrame(
                confidence_data
            )

            st.dataframe(
                confidence_df,
                use_container_width=True
            )    