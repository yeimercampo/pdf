"""
Configuration module for DocuAgent
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

TESSERACT_PATH = os.environ.get(
    "TESSERACT_CMD",
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

POPPLER_PATH = os.environ.get(
    "POPPLER_PATH",
    r"C:\Program Files\poppler\Library\bin"
)

DEFAULT_LANGUAGES = ["spa", "eng"]

DEFAULT_DPI = 300

OCR_PSM = 6

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-4o")

DENOISE_H = 10
DENOISE_TEMPLATE_WINDOW = 7
DENOISE_SEARCH_WINDOW = 21

BINARY_BLOCK_SIZE = 11
BINARY_C = 2