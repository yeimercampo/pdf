"""
Main Pipeline Processor
"""

import os
from pathlib import Path

from docuagent import config
from docuagent.core import (
    convert_pdf_to_images,
    preprocess_image,
    extract_text,
    create_searchable_pdf
)
from docuagent.llm import correct_text_with_llm


class ProcessPipeline:
    """
    Pipeline principal para procesamiento de documentos.
    
    Uso:
        pipeline = ProcessPipeline()
        result = pipeline.run("entrada.pdf", "salida.pdf")
    """
    
    def __init__(self, dpi: int = None, languages: list = None):
        """
        Inicializa el pipeline.
        
        Args:
            dpi: Resolución para conversión (default: 300)
            languages: Idiomas OCR (default: ['spa', 'eng'])
        """
        self.dpi = dpi or config.DEFAULT_DPI
        self.languages = languages or config.DEFAULT_LANGUAGES
    
    def run(
        self, 
        input_pdf: str, 
        output_pdf: str,
        use_llm: bool = False,
        api_key: str = None,
        extract_only: bool = False
    ) -> dict:
        """
        Ejecuta el pipeline completo de procesamiento.
        
        Args:
            input_pdf: PDF de entrada
            output_pdf: PDF de salida
            use_llm: Usar corrección LLM
            api_key: API key para LLM
            extract_only: Solo extraer texto, no generar PDF
        
        Returns:
            Diccionario con resultados
        """
        results = {
            "input": input_pdf,
            "output": output_pdf,
            "pages": 0,
            "text": "",
            "success": False,
            "errors": []
        }
        
        try:
            print(f"1. Convirtiendo PDF a imagenes...")
            images = convert_pdf_to_images(input_pdf, dpi=self.dpi)
            results["pages"] = len(images)
            print(f"   [OK] {len(images)} paginas")
            
            all_text = []
            
            for i, img in enumerate(images):
                print(f"2. Preprocesando pagina {i+1}...")
                img_processed = preprocess_image(img)
                
                print(f"3. Extrayendo texto (OCR)...")
                text = extract_text(img_processed)
                all_text.append(text)
                
                if use_llm and api_key:
                    print(f"4. Corrigiendo con LLM...")
                    text = correct_text_with_llm(text, api_key)
                    all_text[i] = text
            
            full_text = "\n".join(all_text)
            results["text"] = full_text
            
            if extract_only:
                results["success"] = True
                print("[OK] Extraccion completada")
                return results
            
            print(f"5. Generando PDF buscable...")
            success = create_searchable_pdf(
                input_pdf, 
                output_pdf, 
                self.languages
            )
            
            results["success"] = success
            
            if success:
                print("[OK] Pipeline completado!")
            else:
                results["errors"].append("Error al generar PDF buscable")
            
            return results
        
        except Exception as e:
            results["errors"].append(str(e))
            print(f"Error: {e}")
            return results
    
    def extract_text_only(self, input_pdf: str) -> str:
        """Extrae texto sin generar PDF"""
        images = convert_pdf_to_images(input_pdf, dpi=self.dpi)
        
        all_text = []
        for img in images:
            img_processed = preprocess_image(img)
            text = extract_text(img_processed)
            all_text.append(text)
        
        return "\n".join(all_text)


def process_batch(input_dir: str, output_dir: str, **kwargs) -> list:
    """
    Procesa múltiples PDFs en un directorio.
    
    Args:
        input_dir: Directorio con PDFs de entrada
        output_dir: Directorio para PDFs de salida
        **kwargs: Argumentos para ProcessPipeline.run()
    
    Returns:
        Lista de resultados
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    pdf_files = list(input_path.glob("*.pdf"))
    
    results = []
    pipeline = ProcessPipeline()
    
    for pdf_file in pdf_files:
        output_file = output_path / pdf_file.name
        
        result = pipeline.run(
            str(pdf_file),
            str(output_file),
            **kwargs
        )
        results.append(result)
    
    return results