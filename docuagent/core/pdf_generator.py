"""
PDF Generator - Creates Searchable PDFs
"""

import subprocess
import os
from pathlib import Path

from docuagent import config


def create_searchable_pdf(
    input_pdf: str, 
    output_pdf: str, 
    languages: list = ["spa", "eng"]
) -> bool:
    """
    Genera un PDF con capa de texto búsquedas usando OCRmyPDF.
    
    Args:
        input_pdf: Ruta del PDF de entrada
        output_pdf: Ruta del PDF de salida
        languages: Lista de idiomas ['spa', 'eng']
    
    Returns:
        True si exitoso, False caso contrario
    """
    if languages is None:
        languages = config.DEFAULT_LANGUAGES
    
    if not os.path.exists(input_pdf):
        raise FileNotFoundError(f"Input PDF no encontrado: {input_pdf}")
    
    try:
        import ocrmypdf
        from ocrmypdf import OcrOptions
        
        options = OcrOptions(
            input_file=input_pdf,
            output_file=output_pdf,
            languages=languages
        )
        
        ocrmypdf.ocr(options)
        return True
    
    except Exception as primary_err:
        return _create_searchable_pdf_subprocess(
            input_pdf, 
            output_pdf, 
            languages
        )


def _create_searchable_pdf_subprocess(
    input_pdf: str, 
    output_pdf: str, 
    languages: list
) -> bool:
    """Método alternativo usando subprocess"""
    lang_str = "+".join(languages)
    
    try:
        result = subprocess.run(
            ["ocrmypdf", "-l", lang_str, input_pdf, output_pdf],
            capture_output=True,
            text=True,
            timeout=600
        )
        
        if result.returncode == 0:
            return True
        
        return False
    
    except FileNotFoundError:
        print("Error: ocrmypdf no está en PATH")
        return False
    
    except Exception as e:
        print(f"Error en subprocess: {e}")
        return False


def verify_searchable(pdf_path: str) -> bool:
    """
    Verifica si un PDF tiene texto seleccionable.
    
    Args:
        pdf_path: Ruta al PDF
    
    Returns:
        True si tiene texto
    """
    try:
        import PyPDF2
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                if page.extract_text():
                    return True
        return False
    except Exception:
        return False