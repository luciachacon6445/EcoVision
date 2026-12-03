# Model Card — EcoVision YOLOv8n

## Resumen

Detector de objetos para localizar y clasificar residuos en cinco clases: CARDBOARD, GLASS, METAL, PAPER y PLASTIC. Se usa desde una cámara o un video mediante `app/main.py`.

## Uso previsto

Prototipo educativo para apoyar la identificación visual de materiales reciclables. No determina por sí solo la forma correcta de desechar todos los productos ni sustituye las reglas locales de reciclaje.

## Datos

- Fuente: [GARBAGE CLASSIFICATION 3, versión 2](https://universe.roboflow.com/material-identification/garbage-classification-3/dataset/2), Material Identification, Roboflow Universe.
- Licencia indicada por la fuente: CC BY 4.0.
- Tamaño: 10,464 imágenes; 7,325 train, 2,093 validación y 1,046 prueba.
- Clases originales: BIODEGRADABLE, CARDBOARD, GLASS, METAL, PAPER y PLASTIC.
- Clases usadas: CARDBOARD, GLASS, METAL, PAPER y PLASTIC. Se excluyó BIODEGRADABLE.
- Se detectaron y omitieron 17 líneas de anotación inválidas durante el preprocesamiento.

## Entrenamiento

- Arquitectura: YOLOv8n, pesos preentrenados `yolov8n.pt`.
- Tarea: detección de objetos.
- Épocas: 15; tamaño de imagen: 640; batch: 16; semilla: 42; paciencia: 4.
- Entorno: Google Colab, GPU Tesla T4; Ultralytics 8.4.225.
- Mejor checkpoint: `app/weights/best.pt`.

## Métricas

| Conjunto | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---:|---:|---:|---:|
| Validación | 0.692 | 0.533 | 0.612 | 0.444 |
| Prueba | 0.661 | 0.563 | 0.618 | 0.453 |

En la aplicación optimizada (inferencia a 416 píxeles, cámara a 640 × 480), las capturas mostraron entre 10.8 y 12.5 FPS. El equipo exacto de esas mediciones no quedó registrado.

La demostración externa incluyó un video propio con cuatro objetos y capturas de vidrio, cartón, plástico y papel. Se reportó el FPS observado; no se calcularon precision/recall del video por falta de anotaciones cuadro por cuadro.

## Comportamiento observado y limitaciones

- En las pruebas visuales reconoció una botella de vidrio y una caja de cartón.
- Hubo predicciones superpuestas sobre una botella de plástico.
- Una hoja de papel no fue detectada cuando el umbral estaba en 69%; umbrales mayores pueden descartar objetos con menor confianza.
- El desempeño cambia con iluminación, fondo, distancia, orientación y calidad de la cámara.
- La reducción de `imgsz` mejora la velocidad observada, pero puede afectar objetos pequeños o detalles finos.
- No se completó una comparación con YOLOv8s ni una evaluación de interpretabilidad.

## Consideraciones de uso

Presentar las métricas junto con el conjunto evaluado y el umbral usado. Revisar manualmente las detecciones y no tratar el modelo como autoridad para decidir el destino de un residuo.

## Créditos

Dataset: Material Identification, *GARBAGE CLASSIFICATION 3*, versión 2, Roboflow Universe, CC BY 4.0. El proyecto EcoVision realizó la selección de cinco clases, el preprocesamiento descrito, el entrenamiento y la evaluación reportados aquí.
