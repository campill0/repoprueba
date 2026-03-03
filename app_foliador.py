from __future__ import annotations

import io
import os
import tkinter as tk
from tkinter import filedialog, messagebox

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import black, white
from reportlab.pdfgen import canvas


def crear_overlay_numero(ancho: float, alto: float, texto: str, margen_x: float, margen_y: float) -> bytes:
    """Crea un PDF en memoria con el número de página para superponerlo."""
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=(ancho, alto))

    fuente = "Helvetica"
    tam_fuente = 11
    padding_x = 4
    padding_y = 2

    c.setFont(fuente, tam_fuente)

    texto_ancho = c.stringWidth(texto, fuente, tam_fuente)
    x_derecha = ancho - margen_x
    y_base = margen_y

    caja_x = x_derecha - texto_ancho - (padding_x * 2)
    caja_y = y_base - padding_y
    caja_ancho = texto_ancho + (padding_x * 2)
    caja_alto = tam_fuente + (padding_y * 2)

    c.setFillColor(white)
    c.setStrokeColor(black)
    c.setLineWidth(1)
    c.rect(caja_x, caja_y, caja_ancho, caja_alto, fill=1, stroke=1)

    c.setFillColor(black)
    c.drawRightString(x_derecha - padding_x, y_base + padding_y, texto)

    c.save()
    buffer.seek(0)
    return buffer.getvalue()


def foliar_pdf(
    ruta_entrada: str,
    ruta_salida: str,
    prefijo: str = "Página",
    inicio: int = 1,
    margen_x: float = 30,
    margen_y: float = 20,
) -> None:
    """Agrega foliado a todas las páginas del PDF de entrada y guarda el resultado."""
    reader = PdfReader(ruta_entrada)
    writer = PdfWriter()

    for indice, pagina in enumerate(reader.pages):
        numero_folio = inicio + indice
        ancho = float(pagina.mediabox.width)
        alto = float(pagina.mediabox.height)

        texto = f"{prefijo} {numero_folio}" if prefijo else str(numero_folio)
        overlay_pdf = crear_overlay_numero(ancho, alto, texto, margen_x, margen_y)
        overlay_reader = PdfReader(io.BytesIO(overlay_pdf))

        pagina.merge_page(overlay_reader.pages[0])
        writer.add_page(pagina)

    with open(ruta_salida, "wb") as archivo_salida:
        writer.write(archivo_salida)


class AppFoliador(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Foliador de PDF")
        self.geometry("560x320")
        self.resizable(False, False)

        self.ruta_pdf = tk.StringVar()
        self.prefijo = tk.StringVar(value="Página")
        self.inicio = tk.StringVar(value="1")
        self.estado = tk.StringVar(value="Selecciona un PDF para comenzar")

        self._construir_ui()

    def _construir_ui(self) -> None:
        frame = tk.Frame(self, padx=16, pady=16)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Archivo PDF:").grid(row=0, column=0, sticky="w")

        tk.Entry(frame, textvariable=self.ruta_pdf, width=46).grid(
            row=1, column=0, padx=(0, 8), pady=6, sticky="we"
        )

        tk.Button(frame, text="Buscar...", command=self._seleccionar_pdf).grid(row=1, column=1, pady=6)

        tk.Label(frame, text="Prefijo de folio (opcional):").grid(row=2, column=0, sticky="w", pady=(10, 0))
        tk.Entry(frame, textvariable=self.prefijo, width=22).grid(row=3, column=0, sticky="w", pady=6)

        tk.Label(frame, text="Número inicial:").grid(row=4, column=0, sticky="w", pady=(10, 0))
        tk.Entry(frame, textvariable=self.inicio, width=10).grid(row=5, column=0, sticky="w", pady=6)

        tk.Button(
            frame,
            text="Foliar PDF",
            command=self._ejecutar_foliado,
            bg="#1f6feb",
            fg="white",
            padx=16,
            pady=8,
        ).grid(row=6, column=0, columnspan=2, pady=(16, 6))

        tk.Label(frame, textvariable=self.estado, fg="#444", anchor="w", justify="left").grid(
            row=7, column=0, columnspan=2, sticky="we", pady=(8, 0)
        )

        frame.columnconfigure(0, weight=1)

    def _seleccionar_pdf(self) -> None:
        ruta = filedialog.askopenfilename(
            title="Selecciona un PDF",
            filetypes=[("Archivos PDF", "*.pdf")],
        )
        if ruta:
            self.ruta_pdf.set(ruta)
            self.estado.set(f"Archivo seleccionado: {os.path.basename(ruta)}")

    def _ejecutar_foliado(self) -> None:
        ruta_entrada = self.ruta_pdf.get().strip()
        prefijo = self.prefijo.get().strip()

        if not ruta_entrada:
            messagebox.showwarning("Falta archivo", "Selecciona un archivo PDF primero.")
            return

        if not os.path.isfile(ruta_entrada):
            messagebox.showerror("Archivo inválido", "El archivo seleccionado no existe.")
            return

        try:
            inicio = int(self.inicio.get().strip())
            if inicio < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Número inicial inválido", "Ingresa un número inicial entero mayor o igual a 1.")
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
            self.estado.set("Procesando PDF...")
            self.update_idletasks()
            foliar_pdf(ruta_entrada, ruta_salida, prefijo=prefijo, inicio=inicio)
            self.estado.set(f"Listo: {os.path.basename(ruta_salida)}")
            messagebox.showinfo("Listo", f"PDF foliado guardado en:\n{ruta_salida}")
        except Exception as exc:  # noqa: BLE001
            self.estado.set("Error al foliar el PDF")
            messagebox.showerror("Error", f"No se pudo foliar el PDF:\n{exc}")


if __name__ == "__main__":
    app = AppFoliador()
    app.mainloop()
