"""
PDF to Image Converter
"""

from pdf2image import convert_from_path
from pathlib import Path
import os


def convert_pdf_to_images(pdf_path: str, dpi: int = 300) -> list:
    """
    Convierte cada página del PDF en una imagen PIL.
    
    Args:
        pdf_path: Ruta al archivo PDF
        dpi: Resolución de conversión (default: 300)
    
    Returns:
        Lista de imágenes PIL (una por página)
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF no encontrado: {pdf_path}")
    
    images = convert_from_path(pdf_path, dpi=dpi)
    return images


def get_page_count(pdf_path: str) -> int:
    """Retorna el número de páginas del PDF"""
    from pdf2image import convert_from_path
    images = convert_from_path(pdf_path, dpi=72)
    return len(images)