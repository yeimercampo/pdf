"""
CLI Entry Point for DocuAgent
"""

import argparse
import sys
import os

from docuagent import config
from docuagent.pipeline import ProcessPipeline, process_batch


def cmd_convert(args):
    """Comando: convert - Convierte un PDF"""
    pipeline = ProcessPipeline(
        dpi=args.dpi,
        languages=args.language.split("+") if args.language else None
    )
    
    result = pipeline.run(
        args.input,
        args.output,
        use_llm=args.llm,
        api_key=args.api_key or os.environ.get("OPENAI_API_KEY")
    )
    
    if result["success"]:
        print(f"[OK] Conversion exitosa: {args.output}")
        print(f"  Paginas procesadas: {result['pages']}")
    else:
        print(f"[ERROR] Error: {result['errors']}")
        sys.exit(1)


def cmd_extract(args):
    """Comando: extract - Extrae solo texto"""
    pipeline = ProcessPipeline(
        dpi=args.dpi,
        languages=args.language.split("+") if args.language else None
    )
    
    text = pipeline.extract_text_only(args.input)
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"[OK] Texto extraido: {args.output}")
    else:
        print(text)


def cmd_batch(args):
    """Comando: batch - Procesa directorio completo"""
    results = process_batch(
        args.input_dir,
        args.output_dir,
        use_llm=args.llm,
        api_key=args.api_key or os.environ.get("OPENAI_API_KEY")
    )
    
    success = sum(1 for r in results if r["success"])
    print(f"[OK] {success}/{len(results)} archivos procesados")


def main():
    parser = argparse.ArgumentParser(
        description="DocuAgent AI - Sistema de Digitalización Inteligente"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Comandos")
    
    parser_convert = subparsers.add_parser("convert", help="Convertir PDF a PDF buscable")
    parser_convert.add_argument("input", help="PDF de entrada")
    parser_convert.add_argument("output", help="PDF de salida")
    parser_convert.add_argument("--dpi", type=int, default=300, help="DPI (default: 300)")
    parser_convert.add_argument("--language", default="spa+eng", help="Idiomas")
    parser_convert.add_argument("--llm", action="store_true", help="Usar corrección LLM")
    parser_convert.add_argument("--api-key", help="API key de OpenAI")
    parser_convert.set_defaults(func=cmd_convert)
    
    parser_extract = subparsers.add_parser("extract", help="Extraer texto de PDF")
    parser_extract.add_argument("input", help="PDF de entrada")
    parser_extract.add_argument("--output", "-o", help="Archivo de salida (opcional)")
    parser_extract.add_argument("--dpi", type=int, default=300, help="DPI")
    parser_extract.add_argument("--language", default="spa+eng", help="Idiomas")
    parser_extract.set_defaults(func=cmd_extract)
    
    parser_batch = subparsers.add_parser("batch", help="Procesar directorio")
    parser_batch.add_argument("input_dir", help="Directorio de entrada")
    parser_batch.add_argument("output_dir", help="Directorio de salida")
    parser_batch.add_argument("--llm", action="store_true", help="Usar LLM")
    parser_batch.add_argument("--api-key", help="API key")
    parser_batch.set_defaults(func=cmd_batch)
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()