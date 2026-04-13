from setuptools import setup, find_packages

setup(
    name="docuagent",
    version="1.0.0",
    description="Sistema Inteligente de Digitalización de Documentos",
    author="DocuAgent Team",
    packages=find_packages(),
    install_requires=[
        "pdf2image>=1.17.0",
        "pytesseract>=0.3.10",
        "opencv-python-headless>=4.10.0",
        "pillow>=10.4.0",
        "numpy>=1.26.0",
        "ocrmypdf>=18.0.0",
        "PyPDF2>=3.0.0",
        "openai>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "docuagent=docuagent.cli.main:main",
        ],
    },
    python_requires=">=3.10",
)