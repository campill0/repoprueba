# Foliador de PDF (Windows)

Aplicación de escritorio en Python (Tkinter) para seleccionar un PDF y agregar folios (número de página) automáticamente.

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
2. (Opcional) Cambia el prefijo de foliado (por ejemplo: `Folio`).
3. Presiona **Foliar PDF**.
4. Elige dónde guardar el nuevo archivo.

## Crear ejecutable para Windows

Si quieres distribuirlo como app de escritorio sin instalar Python:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name foliador_pdf app_foliador.py
```

El `.exe` se genera en la carpeta `dist/`.
