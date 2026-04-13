"""
Interfaz Gráfica para DocuAgent - Convertidor de PDF a PDF Buscable
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
from pathlib import Path
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class DocuAgentGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("DocuAgent - PDF a PDF Buscable")
        self.root.geometry("900x750")
        self.root.resizable(True, True)

        self.input_file = tk.StringVar()
        self.output_path = ""
        
        self._build_ui()

    def _build_ui(self):
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True)

        header = tk.Frame(main_frame, bg="#2c3e50", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="DocuAgent", font=("Arial", 24, "bold"), 
                 bg="#2c3e50", fg="white").pack(pady=15)
        
        tk.Label(main_frame, text="Convierte PDFs escaneados en documentos con texto selectable y buscable",
                 font=("Arial", 10), bg="#f0f0f0", fg="#666").pack(pady=(10, 20))

        input_frame = tk.Frame(main_frame, bg="#f0f0f0")
        input_frame.pack(fill=tk.X, padx=30, pady=5)

        tk.Label(input_frame, text="PDF de entrada:", font=("Arial", 11, "bold"), 
                 bg="#f0f0f0").pack(anchor=tk.W)
        
        input_row = tk.Frame(input_frame, bg="#f0f0f0")
        input_row.pack(fill=tk.X, pady=5)
        
        tk.Entry(input_row, textvariable=self.input_file, font=("Arial", 10), 
                 width=45).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(input_row, text="Seleccionar", command=self._select_input,
                  bg="#3498db", fg="white", relief=tk.FLAT, padx=15).pack(side=tk.LEFT)

        self.btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        self.btn_frame.pack(pady=15)

        self.convert_btn = tk.Button(self.btn_frame, text="CONVERTIR A PDF BUSCABLE", 
                                     command=self._start_convert,
                                     font=("Arial", 12, "bold"), bg="#27ae60", fg="white",
                                     relief=tk.FLAT, padx=30, pady=10, cursor="hand2")
        self.convert_btn.pack()

        self.loading_frame = None
        self.download_frame = None

    def _select_input(self):
        filename = filedialog.askopenfilename(
            title="Seleccionar PDF",
            filetypes=[("PDF files", "*.pdf")]
        )
        if filename:
            self.input_file.set(filename)
            self._hide_download()
            self._hide_loading()

    def _show_loading(self):
        self.convert_btn.config(state=tk.DISABLED, bg="#95a5a6", cursor="watch")
        self._hide_download()
        
        self.loading_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.loading_frame.pack(fill=tk.X, padx=30, pady=10)
        
        loading_box = tk.Frame(self.loading_frame, bg="#2c3e50", bd=0)
        loading_box.pack(fill=tk.X, ipady=10)
        
        self.loading_title = tk.Label(loading_box, text="CONVERTENDO...", font=("Arial", 12, "bold"),
                                      bg="#2c3e50", fg="white")
        self.loading_title.pack(pady=(10, 5))
        
        self.loading_text = tk.Label(loading_box, text="Iniciando...", font=("Arial", 10),
                                     bg="#2c3e50", fg="#3498db")
        self.loading_text.pack()
        
        self.loading_status = tk.Label(loading_box, text="", font=("Arial", 9),
                                       bg="#2c3e50", fg="#888888")
        self.loading_status.pack(pady=5)
        
        self.progress_canvas = tk.Canvas(loading_box, width=500, height=15, bg="#1a252f", highlightthickness=0)
        self.progress_canvas.pack(pady=(5, 10))
        
        self.progress_bar = self.progress_canvas.create_rectangle(0, 0, 0, 15, fill="#27ae60", width=0)
        
        self.root.update()

    def _update_loading(self, text, status, progress=None):
        if self.loading_text:
            self.loading_text.config(text=text)
        if self.loading_status:
            self.loading_status.config(text=status)
        if progress is not None and hasattr(self, 'progress_bar'):
            self.progress_canvas.coords(self.progress_bar, 0, 0, progress * 5, 15)
        self.root.update()

    def _hide_loading(self):
        if self.loading_frame:
            self.loading_frame.pack_forget()
            self.loading_frame = None

    def _start_convert(self):
        if not self.input_file.get():
            messagebox.showerror("Error", "Selecciona un archivo PDF de entrada")
            return

        self._show_loading()
        self._update_loading("Preparando...", "Iniciando conversion", 5)

        thread = threading.Thread(target=self._convert, daemon=True)
        thread.start()

    def _convert(self):
        try:
            self.root.after(0, lambda: self._update_loading("Convirtiendo PDF", "Extrayendo paginas...", 10))
            
            base = Path(self.input_file.get()).stem
            downloads = os.path.expanduser("~/Downloads")
            output_path = os.path.join(downloads, f"{base}_buscable.pdf")
            
            self.root.after(0, lambda: self._update_loading("Procesando imagenes", "Convirtiendo a imagenes...", 25))
            self.root.update()
            
            from docuagent.core import convert_pdf_to_images, preprocess_image
            
            images = convert_pdf_to_images(self.input_file.get(), dpi=300)
            pages = len(images)
            
            self.root.after(0, lambda: self._update_loading("Extrayendo texto", f"Procesando {pages} paginas...", 40))
            self.root.update()
            
            for i, img in enumerate(images):
                img_processed = preprocess_image(img)
                from docuagent.core import extract_text
                text = extract_text(img_processed)
                
                pct = 40 + ((i + 1) / pages * 50)
                self.root.after(0, lambda p=i+1, t=pages, x=pct: self._update_loading(
                    f"Extrayendo texto", f"Pagina {p}/{t} procesada", x))
                self.root.update()
            
            self.root.after(0, lambda: self._update_loading("Generando PDF", "Creando PDF buscable...", 95))
            self.root.update()
            
            from docuagent.core import create_searchable_pdf
            success = create_searchable_pdf(self.input_file.get(), output_path, ["spa", "eng"])
            
            result = {"success": success, "pages": pages, "output": output_path}
            self.root.after(0, lambda: self._on_complete(result))
            
        except Exception as e:
            self.root.after(0, lambda: self._on_error(str(e)))

    def _on_complete(self, result):
        self._hide_loading()
        self.convert_btn.config(state=tk.NORMAL, bg="#27ae60", cursor="hand2")
        
        if result["success"]:
            self.output_path = result["output"]
            self._show_download_option(result["pages"])
        else:
            messagebox.showerror("Error", "Error en la conversion")

    def _show_download_option(self, pages):
        self.download_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.download_frame.pack(fill=tk.X, padx=30, pady=10)
        
        success_frame = tk.Frame(self.download_frame, bg="#d5f5e3", bd=1, relief=tk.SOLID)
        success_frame.pack(fill=tk.X)
        
        tk.Label(success_frame, text="✓ Conversion completada", font=("Arial", 12, "bold"),
                 bg="#d5f5e3", fg="#27ae60").pack(pady=10)
        
        tk.Label(success_frame, text=f"Paginas procesadas: {pages}", font=("Arial", 10),
                 bg="#d5f5e3", fg="#333").pack()
        
        tk.Label(success_frame, text=f"Archivo: {os.path.basename(self.output_path)}", font=("Arial", 10),
                 bg="#d5f5e3", fg="#666").pack(pady=(0, 10))
        
        btn_row = tk.Frame(self.download_frame, bg="#f0f0f0")
        btn_row.pack(pady=15)
        
        tk.Button(btn_row, text="DESCARGAR PDF", 
                  command=self._download_file,
                  font=("Arial", 11, "bold"), bg="#3498db", fg="white",
                  relief=tk.FLAT, padx=20, pady=8).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_row, text="ABRIR CARPETA", 
                  command=self._open_folder,
                  font=("Arial", 11), bg="#95a5a6", fg="white",
                  relief=tk.FLAT, padx=15, pady=8).pack(side=tk.LEFT, padx=10)

    def _hide_download(self):
        if self.download_frame:
            self.download_frame.pack_forget()
            self.download_frame = None

    def _download_file(self):
        destino = filedialog.asksaveasfilename(
            title="Guardar PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile=os.path.basename(self.output_path)
        )
        
        if destino:
            import shutil
            shutil.copy2(self.output_path, destino)
            messagebox.showinfo("Exito", f"PDF guardado en:\n{destino}")

    def _open_folder(self):
        os.startfile(os.path.dirname(self.output_path))

    def _on_error(self, error):
        self._hide_loading()
        self.convert_btn.config(state=tk.NORMAL, bg="#27ae60", cursor="hand2")
        messagebox.showerror("Error", error)


def main():
    root = tk.Tk()
    app = DocuAgentGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()