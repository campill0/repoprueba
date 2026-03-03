import os
import tkinter as tk
from tkinter import filedialog, messagebox

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import black
from reportlab.pdfgen import canvas


def crear_overlay_numero(ancho: float, alto: float, texto: str, ruta_overlay: str) -> None:
    """Crea un PDF temporal con el número de página para superponerlo."""
    c = canvas.Canvas(ruta_overlay, pagesize=(ancho, alto))
    c.setFont("Helvetica", 11)
    c.setFillColor(black)
    c.drawRightString(ancho - 30, 20, texto)
    c.save()


def foliar_pdf(ruta_entrada: str, ruta_salida: str, prefijo: str = "Página") -> None:
    reader = PdfReader(ruta_entrada)
    writer = PdfWriter()

    for i, pagina in enumerate(reader.pages, start=1):
        ancho = float(pagina.mediabox.width)
        alto = float(pagina.mediabox.height)

        ruta_overlay = "_overlay_temp.pdf"
        crear_overlay_numero(ancho, alto, f"{prefijo} {i}", ruta_overlay)

        overlay_reader = PdfReader(ruta_overlay)
        pagina.merge_page(overlay_reader.pages[0])
        writer.add_page(pagina)

        if os.path.exists(ruta_overlay):
            os.remove(ruta_overlay)

    with open(ruta_salida, "wb") as f:
        writer.write(f)


class AppFoliador(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Foliador de PDF")
        self.geometry("520x250")
        self.resizable(False, False)

        self.ruta_pdf = tk.StringVar()
        self.prefijo = tk.StringVar(value="Página")

        self._construir_ui()

    def _construir_ui(self) -> None:
        frame = tk.Frame(self, padx=16, pady=16)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Archivo PDF:").grid(row=0, column=0, sticky="w")

        entry = tk.Entry(frame, textvariable=self.ruta_pdf, width=45)
        entry.grid(row=1, column=0, padx=(0, 8), pady=6, sticky="we")

        tk.Button(frame, text="Buscar...", command=self._seleccionar_pdf).grid(row=1, column=1, pady=6)

        tk.Label(frame, text="Prefijo de folio (opcional):").grid(row=2, column=0, sticky="w", pady=(12, 0))
        tk.Entry(frame, textvariable=self.prefijo, width=20).grid(row=3, column=0, sticky="w", pady=6)

        tk.Button(
            frame,
            text="Foliar PDF",
            command=self._ejecutar_foliado,
            bg="#1f6feb",
            fg="white",
            padx=16,
            pady=8,
        ).grid(row=4, column=0, columnspan=2, pady=(20, 0))

        frame.columnconfigure(0, weight=1)

    def _seleccionar_pdf(self) -> None:
        ruta = filedialog.askopenfilename(
            title="Selecciona un PDF",
            filetypes=[("Archivos PDF", "*.pdf")],
        )
        if ruta:
            self.ruta_pdf.set(ruta)

    def _ejecutar_foliado(self) -> None:
        ruta_entrada = self.ruta_pdf.get().strip()
        prefijo = self.prefijo.get().strip() or "Página"

        if not ruta_entrada:
            messagebox.showwarning("Falta archivo", "Selecciona un archivo PDF primero.")
            return

        if not os.path.isfile(ruta_entrada):
            messagebox.showerror("Archivo inválido", "El archivo seleccionado no existe.")
            return

        ruta_salida = filedialog.asksaveasfilename(
            title="Guardar PDF foliado",
            defaultextension=".pdf",
            filetypes=[("Archivos PDF", "*.pdf")],
            initialfile="foliado.pdf",
        )

        if not ruta_salida:
            return

        try:
            foliar_pdf(ruta_entrada, ruta_salida, prefijo=prefijo)
            messagebox.showinfo("Listo", f"PDF foliado guardado en:\n{ruta_salida}")
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror("Error", f"No se pudo foliar el PDF:\n{exc}")


if __name__ == "__main__":
    app = AppFoliador()
    app.mainloop()
