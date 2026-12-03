# Datasheet — EcoVision

## Resumen

EcoVision usa un conjunto de imágenes de residuos para entrenar un detector educativo que localiza y clasifica cinco materiales reciclables. El usuario previsto incluye estudiantes, docentes y personas que separan residuos.

## Origen y licencia

- Nombre de la fuente: **GARBAGE CLASSIFICATION 3**, versión 2, de Material Identification en Roboflow Universe.
- Enlace: https://universe.roboflow.com/material-identification/garbage-classification-3/dataset/2
- Licencia que muestra la fuente: **CC BY 4.0**. Se debe conservar la atribución al redistribuir el dataset.
- La versión descargada contiene 10,464 imágenes y anotaciones para detección de objetos.

## Composición y clases

El archivo de configuración original declara seis clases. Para el alcance de EcoVision se excluyó BIODEGRADABLE y se conservaron cinco clases:

| Clase | Train (objetos) | Validación (objetos) | Prueba (objetos) |
|---|---:|---:|---:|
| CARDBOARD | 3,381 | 807 | 508 |
| GLASS | 5,575 | 1,619 | 615 |
| METAL | 4,295 | 1,083 | 463 |
| PAPER | 3,098 | 781 | 508 |
| PLASTIC | 4,379 | 983 | 583 |

| Partición | Imágenes |
|---|---:|
| Train | 7,325 |
| Validación | 2,093 |
| Prueba | 1,046 |

Los conteos de clase corresponden a objetos anotados; una imagen puede contener varios objetos. La distribución por partición intenta mantener las clases presentes en los tres conjuntos.

## Anotaciones y preparación

- Formato YOLO de detección: ID de clase y centro/ancho/alto de caja delimitadora normalizados entre 0 y 1.
- Se creó una copia de trabajo; los archivos originales no se modificaron.
- BIODEGRADABLE se eliminó de las anotaciones y los cinco IDs restantes se renumeraron de 0 a 4.
- Una auditoría automática encontró 17 líneas inválidas, que se omitieron.
- La fuente indica auto-orientación y redimensionamiento a 416 × 416. El método original de anotación humana no está descrito en la información consultada.
- YOLO aplicó transformaciones de entrenamiento predeterminadas en memoria; no se alteraron las imágenes de validación o prueba.

## Particiones y fuga de información

Las imágenes se reasignaron a train, validación y prueba en proporción aproximada 70/20/10, con asignación a nivel de imagen y prioridad para clases menos frecuentes. Se fijó semilla 42. El conjunto de prueba no participó en el ajuste del entrenamiento de YOLOv8n.

La fuente no proporciona IDs de sujeto, escena, video o fecha. No se verificaron duplicados ni grupos relacionados entre las particiones; por ello, no se puede descartar por completo que imágenes visualmente similares aparezcan en más de una partición. Esta limitación debe tenerse en cuenta al interpretar las métricas.


## Representación y sesgos conocidos

No hay metadatos de subgrupo como tipo de cámara, lugar, iluminación, región o condiciones de captura. El conjunto mezcla fondos y objetos de apariencia distinta, pero no se puede cuantificar esa representación por falta de etiquetas. El modelo tuvo dificultades con una hoja de papel bajo iluminación limitada y produjo cajas superpuestas en una botella de plástico durante pruebas visuales.

La evidencia propia incluye un video de cuatro objetos y capturas de objetos presentados ante la cámara. Se usó como comprobación cualitativa y de velocidad; no se calcularon mAP, precision ni recall en el video porque no se anotaron sus cuadros.

## Privacidad y uso

El proyecto no requiere datos biométricos. Antes de publicar la evidencia propia, revisar que no aparezcan rostros, nombres u otros datos personales identificables. Las predicciones son una ayuda visual y no sustituyen las reglas locales de reciclaje.


