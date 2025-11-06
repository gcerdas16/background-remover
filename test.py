from rembg import remove
from PIL import Image
from pillow_heif import register_heif_opener
import tkinter as tk
from tkinter import filedialog
import os

# Registrar soporte para HEIC
register_heif_opener()


def remove_background_batch():
    # Preguntar nivel de sensibilidad
    print("\n=== CONFIGURACIÓN DE SENSIBILIDAD ===")
    print("1. Baja (más conservador, mantiene más detalles)")
    print("2. Media (balance, recomendado)")
    print("3. Alta (más agresivo, elimina más)")
    print("4. Personalizado")

    opcion = input("\nElige una opción (1-4) [2]: ").strip() or "2"

    # Configurar parámetros según opción
    if opcion == "1":
        alpha_matting = True
        alpha_matting_foreground_threshold = 270
        alpha_matting_background_threshold = 20
        print("→ Modo: Sensibilidad BAJA (conservador)")
    elif opcion == "3":
        alpha_matting = True
        alpha_matting_foreground_threshold = 200
        alpha_matting_background_threshold = 50
        print("→ Modo: Sensibilidad ALTA (agresivo)")
    elif opcion == "4":
        print("\nValores recomendados:")
        print("- Foreground: 240 (objeto principal)")
        print("- Background: 10-30 (fondo a eliminar)")
        alpha_matting = True
        fg = input("Foreground threshold (50-300) [240]: ").strip() or "240"
        bg = input("Background threshold (1-100) [20]: ").strip() or "20"
        alpha_matting_foreground_threshold = int(fg)
        alpha_matting_background_threshold = int(bg)
        print(f"→ Modo: PERSONALIZADO (fg={fg}, bg={bg})")
    else:
        alpha_matting = True
        alpha_matting_foreground_threshold = 240
        alpha_matting_background_threshold = 10
        print("→ Modo: Sensibilidad MEDIA (recomendado)")

    # Crear ventana de tkinter (oculta) DESPUÉS de configurar
    root = tk.Tk()
    root.withdraw()

    # Abrir selector de archivos
    print("\nSelecciona las imágenes a las que quieres quitar el fondo...")
    file_paths = filedialog.askopenfilenames(
        title="Selecciona las imágenes",
        filetypes=[
            ("Imágenes", "*.png *.jpg *.jpeg *.webp *.bmp *.heic *.HEIC"),
            ("Todos los archivos", "*.*"),
        ],
    )

    if not file_paths:
        print("No se seleccionaron archivos.")
        return

    # Obtener la carpeta donde están las imágenes
    base_dir = os.path.dirname(file_paths[0])

    # Crear carpeta de salida
    output_dir = os.path.join(base_dir, "sin_fondo")
    os.makedirs(output_dir, exist_ok=True)

    print(f"\nProcesando {len(file_paths)} imágenes...")
    print(f"Guardando en: {output_dir}\n")

    # Procesar cada imagen
    for i, file_path in enumerate(file_paths, 1):
        try:
            # Obtener nombre del archivo
            filename = os.path.basename(file_path)
            name, ext = os.path.splitext(filename)

            # Leer imagen
            input_image = Image.open(file_path)

            # Quitar fondo con parámetros ajustados
            output_image = remove(
                input_image,
                alpha_matting=alpha_matting,
                alpha_matting_foreground_threshold=alpha_matting_foreground_threshold,
                alpha_matting_background_threshold=alpha_matting_background_threshold,
                alpha_matting_erode_size=10,
            )

            # Guardar con fondo transparente
            output_path = os.path.join(output_dir, f"{name}_sin_fondo.png")
            output_image.save(output_path)

            print(f"[{i}/{len(file_paths)}] ✓ {filename}")

        except Exception as e:
            print(f"[{i}/{len(file_paths)}] ✗ Error en {filename}: {str(e)}")

    print(f"\n¡Listo! Las imágenes se guardaron en: {output_dir}")


if __name__ == "__main__":
    remove_background_batch()
