# EcoVision


**Sistema de detección de residuos reciclables con visión por computadora.** EcoVision usa YOLOv8n para detectar cinco materiales en cámara o video: cartón, vidrio, metal, papel y plástico.

# Integrante: Lucia Montserrat Chacon Ocegueda  224164455

## Estado del proyecto

- Dataset explorado y preparado en cinco clases.
- Detector YOLOv8n entrenado durante 15 épocas en Google Colab con una GPU Tesla T4.
- Modelo evaluado en validación y en el conjunto de prueba.
- Aplicación local de cámara creada con OpenCV. En las capturas optimizadas registró entre 10.8 y 12.5 FPS.
- La comparación con YOLOv8s y las pruebas de interpretabilidad todavía no se han realizado.

## Arquitectura

```mermaid
flowchart LR
    D["Dataset YOLO de residuos"] --> S["Particiones train / val / test"]
    S --> M["YOLOv8n preentrenado y ajustado"]
    M --> W["best.pt"]
    W --> A["OpenCV: cámara o video"]
    A --> O["Cajas, clase, confianza, contador y FPS"]
```

YOLOv8n se eligió para priorizar velocidad en una computadora personal. Se ajustó con el dataset del proyecto; no se usó solo el modelo preentrenado.

## Clases y dataset

Se usó la versión 2 de **GARBAGE CLASSIFICATION 3** de Material Identification, con licencia indicada como CC BY 4.0. Se excluyó BIODEGRADABLE para mantener las cinco clases objetivo. Las 17 anotaciones inválidas encontradas se omitieron durante la preparación.

| Partición | Imágenes | Cartón | Vidrio | Metal | Papel | Plástico |
|---|---:|---:|---:|---:|---:|---:|
| Entrenamiento | 7,325 | 3,381 | 5,575 | 4,295 | 3,098 | 4,379 |
| Validación | 2,093 | 807 | 1,619 | 1,083 | 781 | 983 |
| Prueba | 1,046 | 508 | 615 | 463 | 508 | 583 |

Los conteos por clase son objetos anotados; una imagen puede contener más de un objeto.

Fuente del dataset: [Roboflow Universe — versión 2](https://universe.roboflow.com/material-identification/garbage-classification-3/dataset/2). Atribución: **Material Identification, GARBAGE CLASSIFICATION 3, versión 2, Roboflow Universe, CC BY 4.0**.

## Resultados

| Evaluación | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---:|---:|---:|---:|
| Validación (2,093 imágenes) | 0.692 | 0.533 | 0.612 | 0.444 |
| Prueba (1,046 imágenes) | 0.661 | 0.563 | 0.618 | 0.453 |

En la prueba local optimizada se observaron 10.8, 11.4 y 12.5 FPS en tres capturas. Son mediciones puntuales; el rendimiento puede cambiar según la computadora y la escena.

| Configuración de inferencia | FPS observados |
|---|---:|
| Antes: tamaño 640 | 6.4–8.1 |
| Optimizada: tamaño 416, cámara 640 × 480 | 10.8–12.5 |


## Evidencia de cámara

- [Video de demostración con cuatro objetos](<docs/evidencias/video%20objetos.mp4>)
- Capturas: [cartón](<docs/evidencias/prueba%20carton.png>), [papel](<docs/evidencias/prueba%20papel.png>), [plástico](<docs/evidencias/prueba%20plastico.png>) y [vidrio](<docs/evidencias/prueba%20vidrio.png>).

## Ejecutar la aplicación en Windows

El archivo de pesos  está `app/weights/best.pt`. Para preparar un entorno limpio con PyTorch para CPU:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install ultralytics opencv-python
```

Inicia la cámara:

```powershell
.\.venv\Scripts\python.exe app\main.py
```

La ventana muestra cajas, clase, confianza, objetos detectados y FPS. Ajusta la confianza con el control superior. También admite un archivo de video, por ejemplo:

```powershell
.\.venv\Scripts\python.exe app\main.py --source "C:\ruta\al\video.mp4"
```

La aplicación usa entrada de cámara de 640 × 480 e inferencia de 416 píxeles para aumentar la velocidad. Una resolución de inferencia menor puede reducir el detalle de objetos pequeños.

## Archivos principales

- `notebooks/EcoVision.ipynb`: exploración, preparación y repartición del dataset.
- `app/main.py`: aplicación local de cámara o video.
- `app/weights/best.pt`: mejor checkpoint del entrenamiento YOLOv8n.
- `MODEL_CARD.md`: ficha del modelo, métricas y limitaciones.
- `docs/datasheet.md`: ficha y proceso del dataset.

## Limitaciones conocidas

El resultado depende de la luz, el fondo, el tamaño del objeto y el umbral de confianza. En la prueba visual, a 45% de confianza no se detectó una hoja de papel; en otra escena hubo cajas superpuestas sobre una botella de plástico. La iluminación baja también dificultó distinguir más de un objeto. EcoVision es una herramienta de apoyo y sus predicciones deben revisarse.

## Uso de IA generativa y créditos


Utilicé ChatGPT como herramienta y apoyo para revisar código y documentación, para hacer la copia de las imágenes en drive. Yo entrené y evalué el modelo para comprobar si los obejos que detectaba realmente era los que decia.


