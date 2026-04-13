# Plan Estratégico: Sistema Inteligente de Digitalización y Reconocimiento de Documentos

## Descripción de la Problemática
Una entidad necesita convertir un gran volumen de documentos físicos en formato digital (PDF). El requerimiento principal es que los documentos resultantes no sean simples imágenes escaneadas, sino documentos con **texto seleccionable, buscable y estructurado**, manteniendo la apariencia del documento original pero mejorando su accesibilidad y utilidad mediante metadatos e indexación.

## Solución Propuesta: "DocuAgent AI"
Se propone un sistema automatizado basado en Inteligencia Artificial y un "Agente Especializado" que no solo realice Reconocimiento Óptico de Caracteres (OCR), sino que entienda el contenido, corrija errores de escaneo y genere un archivo PDF enriquecido (PDF/A).

### Funciones del Agente Especializado
1.  **Reconocedor (OCR Inteligente):** Extrae el texto de la imagen escaneada detectando la estructura (párrafos, columnas, tablas, firmas).
2.  **Corrector (LLM Post-procesamiento):** Usa Modelos de Lenguaje (LLM) para entender el contexto y corregir errores típicos de OCR (ej. confundir "0" con "O", "l" con "1").
3.  **Clasificador y Extractor:** Identifica qué tipo de documento es (Contrato, Factura, Acta, etc.) y extrae entidades clave (Fechas, Nombres, Montos, Cédulas).
4.  **Maquetador (Generador PDF):** Crea un PDF invisible superpuesto a la imagen mejorada, o bien, reconstruye el documento desde cero con texto nativo, asegurando que se pueda copiar y pegar.

---

## Arquitectura y Módulos del Proyecto

### 1. Módulo de Ingesta y Preprocesamiento
*   **Captura:** Recepción de archivos (escáner en red, subida manual, lote de imágenes).
*   **Limpieza de Imagen (Computer Vision):**
    *   Corrección de inclinación (Deskewing).
    *   Eliminación de ruido (Denoising).
    *   Mejora de contraste y binarización adaptativa.
*   *Herramientas:* OpenCV, ImageMagick, Python.

### 2. Módulo de Extracción (OCR + Estructura)
*   **OCR de Alta Precisión:** Utilizar motores OCR modernos que detectan layouts completos.
*   **Análisis de Layout:** Identificar dónde hay tablas, imágenes y bloques de texto.
*   *Herramientas:* Tesseract OCR (Open Source), o APIs Cloud (Google Cloud Document AI, Azure Document Intelligence, AWS Textract - *recomendado para mayor precisión*).

### 3. Módulo Agente de Inteligencia Artificial (LLM)
*   Se implementa un agente o flujo de trabajo (workflow) que recibe el texto mermado del OCR.
*   **Prompting Especializado:** "Eres un analista de documentos. Revisa este texto extraído por OCR, corrige errores tipográficos basándote en el contexto del documento sin alterar el significado, y extrae los datos clave en formato JSON."
*   *Herramientas:* LangChain o LlamaIndex + Modelos como GPT-4o, Claude 3.5 Sonnet o Gemini 1.5 Pro.

### 4. Módulo de Generación PDF y Almacenamiento
*   **PDF con Capa de Texto (Searchable PDF):** Se ensambla el PDF colocando el texto oculto exactamente detrás de las palabras en la imagen escaneada optimizada.
*   **Metadatos:** Incrustar información clasificada (autor, fecha de tipo, categorías) dentro del PDF.
*   *Herramientas:* PyPDF2, ReportLab, pdf2image, ocrmypdf.

---

## Plan de Ejecución (Fases del Proyecto)

### Fase 1: Prueba de Concepto (PoC) y Prototipo Básico (Semanas 1-2)
*   **Objetivo:** Validar la viabilidad del OCR y la mejora de imagen.
*   **Acciones:**
    *   Crear un script en Python que tome una imagen de prueba.
    *   Limpiar la imagen (OpenCV).
    *   Aplicar OCR (Tesseract o API Cloud).
    *   Generar un PDF básico con el texto y la imagen.

### Fase 2: Desarrollo del Agente de IA (Semanas 3-4)
*   **Objetivo:** Dotar de "inteligencia" al proceso.
*   **Acciones:**
    *   Integrar un LLM (ej. Gemini o OpenAI) para revisar la salida del OCR.
    *   Crear prompts para estructuración de datos.
    *   Evaluación de la calidad del texto corregido vs OCR original.

### Fase 3: Integración y Sistema de Lotes (Pipeline) (Semanas 5-6)
*   **Objetivo:** Procesamiento masivo de documentos.
*   **Acciones:**
    *   Crear un servicio (backend en FastAPI o Flask) que maneje colas de trabajo (Celery/RabbitMQ) para procesar cientos de documentos asincrónicamente.
    *   Implementar el generador final de PDF/A avanzado (ocrmypdf).

### Fase 4: Interfaz de Usuario y Buscador (Opcional pero Recomendado) (Semanas 7-8)
*   **Objetivo:** Interfaz para subir documentos, ver el estado y buscar información.
*   **Acciones:**
    *   Desarrollar una web app simple (React o Vue / Next.js).
    *   Implementar un motor de búsqueda (Elasticsearch o base de datos vectorial) para buscar dentro del texto de los PDFs procesados.

---

## Ideas de Oportunidad para Destacar (Innovación)

1.  **Chat con el Documento (RAG):** Ya que se va a extraer texto de alta calidad, crear un chat donde el usuario pueda preguntarle al sistema: *"¿En qué fecha se firmó el contrato de arrendamiento del 2018?"* y el sistema consulte los PDFs procesados y responda.
2.  **Identificación de Firmas/Sellos:** Entrenar un pequeño modelo de detección de objetos (YOLO) para que el agente certifique automáticamente si el documento físico estaba firmado o sellado.
3.  **Redacción (Censura) Automática:** Si los documentos tienen información sensible (tarjetas de crédito, diagnósticos médicos), el Agente de IA puede detectarlos y crear una versión PDF con esa información tachada en negro de forma automática antes de guardarlo.

---

## Próximos Pasos (Requiere Revisión del Usuario)

> [!IMPORTANT]
> **Decisiones a tomar para iniciar el desarrollo técnico en este repositorio:**

1.  **Enfoque de OCR:** ¿Deseas usar herramientas **gratuitas/Open Source** (como `Tesseract` que requiere más configuración y manejo de errores) o aprovechar servicios en la nube de pago (como `Google Cloud Vision` o `Azure Vision` que son extremadamente precisos desde el inicio)?
2.  **Alcance Inmediato:** ¿Comenzamos creando el **Script / Pipeline base en Python** para tomar un archivo `.jpg` o `.pdf` escaneado y generar un `.pdf` con texto seleccionable como prueba?
3.  **Uso de IA / Agente:** ¿Deseas que desde el inicio implementemos un Agente LLM para corregir el texto y extraer los metadatos?

Espero tu aprobación o comentarios sobre este plan para proceder con el código inicial.
