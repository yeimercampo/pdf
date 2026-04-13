"""
Text Correction using LLM
"""

from docuagent import config

PROMPT_TEMPLATE = """Eres un analista de documentos profesional.
Revisa el siguiente texto extraído por OCR.
Corrige errores tipográficos obvios (0/O, l/1, etc.) basándote en el contexto.
NO alteres el significado original.
NO agregues información nueva.
Devuelve solo el texto corregido.

Texto OCR:
{ocr_text}"""


def correct_text_with_llm(ocr_text: str, api_key: str = None, model: str = None) -> str:
    """
    Corrige errores de OCR usando un LLM.
    
    Args:
        ocr_text: Texto extraído por OCR
        api_key: API key de OpenAI
        model: Modelo a usar (default: gpt-4o)
    
    Returns:
        Texto corregido
    """
    if api_key is None:
        api_key = config.OPENAI_API_KEY
    
    if model is None:
        model = config.OPENAI_MODEL
    
    if not api_key:
        raise ValueError("Se requiere API key de OpenAI")
    
    try:
        from openai import OpenAI
    except ImportError:
        raise ImportError("Instala openai: pip install openai")
    
    client = OpenAI(api_key=api_key)
    
    prompt = PROMPT_TEMPLATE.format(ocr_text=ocr_text)
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content


def extract_entities(ocr_text: str, api_key: str = None) -> dict:
    """
    Extrae entidades clave del documento.
    
    Args:
        ocr_text: Texto del documento
        api_key: API key
    
    Returns:
        Diccionario con entidades extraídas
    """
    if api_key is None:
        api_key = config.OPENAI_API_KEY
    
    entity_prompt = f"""Extrae las siguientes entidades del texto:
- Fechas
- Nombres propios
- Números de documento
- Montos de dinero
- Otros datos relevantes

texto:
{ocr_text}

Responde en JSON:"""
    
    from openai import OpenAI
    client = OpenAI(api_key=api_key)
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": entity_prompt}]
    )
    
    return response.choices[0].message.content