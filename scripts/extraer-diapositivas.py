"""Extrae una imagen por cada cambio de diapositiva de una clase grabada.

Uso:
    python scripts/extraer-diapositivas.py <video.mp4> <carpeta-salida> [--cada 2] [--umbral 6] [--hoja]

- Revisa un fotograma cada `--cada` segundos (por defecto 2).
- Guarda el fotograma cuando la pantalla cambia respecto a la última imagen guardada
  (diferencia media > `--umbral`, en una escala de 0 a 255) y se mantiene estable en el siguiente muestreo,
  para no capturar transiciones a medias.
- Nombre de cada imagen: `HHMMSS.jpg` (minuto de la grabación), para enlazarla desde la nota de clase.
- `--hoja` genera además `hoja-contactos.jpg` con miniaturas numeradas para revisar rápido.

Requiere: pip install opencv-python-headless
"""
import argparse
import os
import sys

import cv2
import numpy as np


def firma(frame):
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return cv2.resize(gris, (160, 90), interpolation=cv2.INTER_AREA).astype(np.int16)


def marca_tiempo(seg):
    seg = int(seg)
    return f"{seg // 3600:02d}{(seg % 3600) // 60:02d}{seg % 60:02d}"


def hoja_contactos(rutas, destino, columnas=6, ancho=320):
    miniaturas = []
    for i, ruta in enumerate(rutas, 1):
        img = cv2.imread(ruta)
        alto = int(img.shape[0] * ancho / img.shape[1])
        img = cv2.resize(img, (ancho, alto))
        etiqueta = f"{i}  {os.path.basename(ruta)[:-4]}"
        cv2.rectangle(img, (0, 0), (ancho, 22), (0, 0, 0), -1)
        cv2.putText(img, etiqueta, (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        miniaturas.append(img)
    if not miniaturas:
        return
    alto = miniaturas[0].shape[0]
    vacio = np.zeros_like(miniaturas[0])
    filas = []
    for i in range(0, len(miniaturas), columnas):
        fila = miniaturas[i:i + columnas]
        fila += [vacio] * (columnas - len(fila))
        filas.append(np.hstack([cv2.resize(m, (ancho, alto)) for m in fila]))
    cv2.imwrite(destino, np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 80])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("salida")
    p.add_argument("--cada", type=float, default=2.0)
    p.add_argument("--umbral", type=float, default=6.0)
    p.add_argument("--hoja", action="store_true")
    a = p.parse_args()

    cap = cv2.VideoCapture(a.video)
    if not cap.isOpened():
        sys.exit(f"No se pudo abrir {a.video}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    total = cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps
    os.makedirs(a.salida, exist_ok=True)

    guardadas, ultima, candidata = [], None, None
    t = 0.0
    while t < total:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, frame = cap.read()
        if not ok:
            break
        f = firma(frame)
        cambia = ultima is None or np.abs(f - ultima).mean() > a.umbral
        if cambia:
            if candidata is not None and np.abs(f - candidata[1]).mean() <= a.umbral / 2:
                ruta = os.path.join(a.salida, marca_tiempo(candidata[0]) + ".jpg")
                cv2.imwrite(ruta, candidata[2], [cv2.IMWRITE_JPEG_QUALITY, 85])
                guardadas.append(ruta)
                ultima, candidata = candidata[1], None
            else:
                candidata = (t, f, frame)
        else:
            candidata = None
        t += a.cada

    if a.hoja:
        hoja_contactos(guardadas, os.path.join(a.salida, "hoja-contactos.jpg"))
    print(f"{len(guardadas)} imágenes en {a.salida} (vídeo de {total / 60:.0f} min)")


if __name__ == "__main__":
    main()
