"""
===========================================================
Configuration File
Project : Street Vendor Detection and District-Wise Analytics
Repository : ASSET_RECOGNITION_AND_MAPPING
===========================================================

This file contains all project-wide paths and configuration
variables. Import these variables wherever required instead
of hardcoding file paths.
"""

from pathlib import Path

# ===========================================================
# Project Root Directory
# ===========================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

# ===========================================================
# Data Directories
# ===========================================================

DATA_DIR = ROOT_DIR / "data"

DATASET_DIR = DATA_DIR / "dataset"
DISTRICT_DATASET_DIR = DATA_DIR / "district_dataset"
IMAGE_DIR = DATA_DIR / "images"

DISTRICTS_CSV = DATA_DIR / "districts.csv"

# ===========================================================
# Source Code Directory
# ===========================================================

SRC_DIR = ROOT_DIR / "src"

# ===========================================================
# Model Directories
# ===========================================================

MODEL_DIR = ROOT_DIR / "models"

PRETRAINED_MODEL_DIR = MODEL_DIR / "pretrained"
RUNS_DIR = MODEL_DIR / "runs"

YOLO_MODEL = PRETRAINED_MODEL_DIR / "yolo11n.pt"

# ===========================================================
# GIS Files
# ===========================================================

GEO_DIR = ROOT_DIR / "geo"

GEOJSON_FILE = GEO_DIR / "ap_districts.geojson"

# ===========================================================
# Templates
# ===========================================================

TEMPLATE_DIR = ROOT_DIR / "templates"

DISTRICT_MAP_TEMPLATE = TEMPLATE_DIR / "district_vendor_map.html"

# ===========================================================
# Documentation
# ===========================================================

DOCS_DIR = ROOT_DIR / "docs"

IMAGES_DIR = DOCS_DIR / "images"

# ===========================================================
# Model Parameters
# ===========================================================

CONFIDENCE_THRESHOLD = 0.25
IOU_THRESHOLD = 0.45
IMAGE_SIZE = 640

# ===========================================================
# Dashboard
# ===========================================================

APP_TITLE = "Street Vendor Detection and District-Wise Analytics"
