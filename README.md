# DocuAgent - Convertidor de PDF a PDF Buscable

Sistema de digitalización de documentos que convierte PDFs escaneados en documentos con texto selectable, buscable y estructurado.

## Problemática

Una entidad necesita convertir un gran volumen de documentos físicos en formato digital (PDF). El requerimiento principal es que los documentos resultantes no sean simples imágenes escaneadas, sino documentos con **texto seleccionable, buscable y estructurado**, manteniendo la apariencia del documento original pero mejorando su accesibilidad y utilidad mediante metadatos e indexación.

## Características

- Convierte PDFs escaneados a PDFs con texto selectable
- Extracción de texto mediante OCR (Tesseract)
- Preprocesamiento de imágenes con OpenCV
- Interfaz gráfica intuitiva
- Progreso en tiempo real
- Soporte para español e inglés

## Requisitos del Sistema

### Software Requerido (no Python)

1. **Tesseract OCR** (requerido)
   - Descargar: https://github.com/UB-Mannheim/tesseract/wiki
   - Instalar y recordar la ruta de instalación (ej: `C:\Program Files\Tesseract-OCR\tesseract.exe`)

2. **Poppler** (requerido para pdf2image)
   - Descargar: https://github.com/oschwartz10612/poppler-windows/releases
   - Extraer y agregar la carpeta `bin` al PATH o configurar en `docuagent/config.py`

### Dependencias Python

```bash
pip install -r requirements.txt
```

Contents de `requirements.txt`:
```
pdf2image>=1.17.0
pytesseract>=0.3.10
opencv-python-headless>=4.10.0
pillow>=10.4.0
numpy>=1.26.0
ocrmypdf>=18.0.0
PyPDF2>=3.0.0
openai>=1.0.0
```

## Instalación

1. **Instalar Tesseract OCR**
   - Descargar de: https://github.com/UB-Mannheim/tesseract/wiki
   - Durante la instalación, seleccionar idiomas: English, Spanish
   - Ruta por defecto: `C:\Program Files\Tesseract-OCR\tesseract.exe`

2. **Instalar Poppler**
   - Descargar de: https://github.com/oschwartz10612/poppler-windows/releases
   - Extraer en: `C:\Program Files\poppler`
   - Agregar `C:\Program Files\poppler\Library\bin` al PATH
   - O editar `docuagent/config.py` para указаar la ruta

3. **Instalar dependencias Python**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar**
   ```bash
   python gui.py
   ```

## Uso

### Interfaz Gráfica (gui.py)

1. Ejecutar: `python gui.py`
2. Click en "Seleccionar" para elegir un PDF escaneado
3. Click en "CONVERTIR A PDF BUSCABLE"
4. Esperar a que termine el procesamiento
5. Click en "DESCARGAR PDF" para guardar el resultado

### Línea de Comandos (run.py)

```bash
# Convertir un PDF
python run.py convert entrada.pdf salida.pdf

# Extraer solo texto
python run.py extract entrada.pdf -o texto.txt

# Procesar directorio completo
python run.py batch ./pdfs/ ./output/
```

## Proceso Técnico

```
PDF Original
    ↓
pdf2image (convertir a imágenes)
    ↓
OpenCV (preprocesamiento: grayscale, denoise, binarize)
    ↓
Tesseract OCR (extracción de texto)
    ↓
ocrmypdf (crear PDF con capa de texto)
    ↓
PDF Buscable (texto selectable y buscable)
```

## Configuración

Editar `docuagent/config.py` para modificar:

- `TESSERACT_PATH`: Ruta al ejecutable de Tesseract
- `POPPLER_PATH`: Ruta a Poppler
- `DEFAULT_LANGUAGES`: Idiomas para OCR (default: ["spa", "eng"])
- `DEFAULT_DPI`: Resolución de conversión (default: 300)

## Estructura del Proyecto

```
parapdf/
├── docuagent/
│   ├── __init__.py
│   ├── config.py          # Configuración
│   ├── core/
│   │   ├── pdf_converter.py   # PDF → Imágenes
│   │   ├── image_processor.py # OpenCV
│   │   ├── ocr_engine.py      # Tesseract
│   │   └── pdf_generator.py   # PDF buscable
│   ├── llm/
│   │   └── text_corrector.py  # Corrección LLM (opcional)
│   ├── pipeline/
│   │   └── processor.py       # Pipeline principal
│   └── cli/
│       └── main.py           # CLI
├── gui.py                   # Interfaz gráfica
├── run.py                   # Punto de entrada CLI
├── requirements.txt
└── README.md
```

## Solución de Problemas

### Error: "Tesseract not found"
- Verificar que Tesseract esté instalado
- Editar `docuagent/config.py` con la ruta correcta

### Error: "Poppler not found"
- Verificar que Poppler esté instalado
- Editar `docuagent/config.py` con la ruta correcta

## Licencia

MIT License