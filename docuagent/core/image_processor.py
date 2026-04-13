"""
Image Preprocessing Module using OpenCV
"""

import cv2
import numpy as np
from PIL import Image

from docuagent import config


def preprocess_image(image: Image.Image) -> Image.Image:
    """
    Preprocesa imagen para mejorar resultados de OCR.
    
    Proceso:
    1. Conversión a escala de grises
    2. Eliminación de ruido (denoising)
    3. Binarización adaptativa
    
    Args:
        image: Imagen PIL original
    
    Returns:
        Imagen PIL procesada
    """
    img = np.array(image)
    
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY) if len(img.shape) == 3 else img
    
    denoised = cv2.fastNlMeansDenoising(
        gray, 
        None, 
        config.DENOISE_H,
        config.DENOISE_TEMPLATE_WINDOW,
        config.DENOISE_SEARCH_WINDOW
    )
    
    binary = cv2.adaptiveThreshold(
        denoised, 
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        config.BINARY_BLOCK_SIZE,
        config.BINARY_C
    )
    
    return Image.fromarray(binary)


def apply_grayscale(image: Image.Image) -> Image.Image:
    """Convierte imagen a escala de grises"""
    img = np.array(image)
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        return Image.fromarray(gray)
    return image


def enhance_contrast(image: Image.Image) -> Image.Image:
    """Mejora el contraste de la imagen"""
    img = np.array(image)
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    else:
        gray = img
    
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(gray)
    
    return Image.fromarray(enhanced)