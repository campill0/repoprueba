# Foliador de PDF (Windows)

Aplicación de escritorio en Python (Tkinter) para seleccionar un PDF y agregar folios automáticamente.

## Qué mejora esta versión

- Foliado **sin archivos temporales en disco** (se genera en memoria).
- Permite definir **prefijo** (ejemplo: `Folio`) o dejarlo vacío para numeración sola.
- Permite elegir el **número inicial** (por ejemplo comenzar en 10).
- El folio se dibuja sobre una **caja blanca con borde negro (1 px)** para mantener legibilidad sobre fondos con imágenes.

## Requisitos

- Python 3.10+
- Windows (recomendado para empaquetar como `.exe`)

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecutar

```bash
python app_foliador.py
```

## Cómo usar

1. Haz clic en **Buscar...** y selecciona un PDF.
2. Ajusta el **prefijo** (opcional).
3. Define el **número inicial**.
4. Presiona **Foliar PDF**.
5. Elige dónde guardar el archivo resultante.

## Crear ejecutable para Windows

Si quieres distribuirlo como app de escritorio sin instalar Python:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name foliador_pdf app_foliador.py
```

El `.exe` se genera en la carpeta `dist/`.
