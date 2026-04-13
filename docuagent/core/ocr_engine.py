"""
OCR Engine using Tesseract
"""

import pytesseract
from PIL import Image
import os

from docuagent import config


def setup_tesseract():
    """Configura la ruta de Tesseract"""
    if os.path.exists(config.TESSERACT_PATH):
        pytesseract.pytesseract.tesseract_cmd = config.TESSERACT_PATH
        return True
    return False


def extract_text(image: Image.Image, lang: str = "spa+eng") -> str:
    """
    Extrae texto de una imagen usando Tesseract OCR.
    
    Args:
        image: Imagen PIL preprocesada
        lang: Idiomas (ej: 'spa+eng', 'eng')
    
    Returns:
        Texto extraído de la imagen
    """
    setup_tesseract()
    
    psm = config.OCR_PSM
    tess_config = f"--psm {psm} -l {lang}"
    
    text = pytesseract.image_to_string(image, config=tess_config)
    
    return text


def extract_with_boxes(image: Image.Image, lang: str = "spa+eng") -> dict:
    """
    Extrae texto con coordenadas de bounding boxes.
    
    Args:
        image: Imagen PIL
        lang: Idiomas
    
    Returns:
        Diccionario con datos de cada palabra
    """
    
    setup_tesseract()
    
    psm = config.OCR_PSM
    tess_config = f"--psm {psm} -l {lang}"
    
    data = pytesseract.image_to_data(
        image, 
        output_type=pytesseract.Output.DICT,
        config=tess_config
    )
    
    return data


def get_available_languages() -> list:
    """Retorna lista de idiomas instalados en Tesseract"""
    setup_tesseract()
    try:
        return pytesseract.get_languages()
    except Exception:
        return []