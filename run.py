#!/usr/bin/env python
"""
DocuAgent AI - Punto de entrada

Uso:
    python run.py convert entrada.pdf salida.pdf
    python run.py extract archivo.pdf
    python run.py batch ./pdfs/ ./output/
"""

from docuagent.cli.main import main

if __name__ == "__main__":
    main()