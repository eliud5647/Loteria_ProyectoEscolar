from PIL import Image
import webbrowser

def combinar_cartas(cartas_paths):
    # Abre las imágenes de las cartas
    imagenes_cartas = [Image.open(path) for path in cartas_paths]

    # Ajusta el tamaño de las imágenes (puedes personalizar según tus necesidades)
    ancho, alto = 100, 150

    resample_method = Image.ANTIALIAS if hasattr(Image, 'ANTIALIAS') else Image.BICUBIC

    imagenes_cartas = [img.resize((ancho, alto), resample=resample_method) for img in imagenes_cartas]

    # Crea una nueva imagen que combina las cartas
    carta_combinada = Image.new('RGB', (ancho * 4, alto * 4))
    for i in range(4):
        for j in range(4):
            carta_combinada.paste(imagenes_cartas[i * 4 + j], (j * ancho, i * alto))

    return carta_combinada

def guardar_imagen(imagen, nombre_archivo):
    imagen.save(nombre_archivo)

def abrir_archivo(c,d):
    guardar_imagen(combinar_cartas(c),d)
    webbrowser.open(d, new=2)


