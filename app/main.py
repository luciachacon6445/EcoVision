"""EcoVision: detección de residuos en cámara o video."""

import argparse
import time
from pathlib import Path

import cv2
from ultralytics import YOLO


def parse_source(value):
    """Convierte "0" en la cámara predeterminada; conserva rutas de video."""
    return int(value) if value.isdigit() else value


def main():
    project_dir = Path(__file__).resolve().parents[1]
    default_weights = project_dir / "app" / "weights" / "best.pt"

    parser = argparse.ArgumentParser(description="Detector de residuos EcoVision")
    parser.add_argument("--weights", default=str(default_weights), help="Ruta al archivo best.pt")
    parser.add_argument("--source", default="0", help="Índice de cámara (0) o ruta a un video")
    parser.add_argument("--conf", type=float, default=0.25, help="Confianza inicial entre 0 y 1")
    parser.add_argument("--imgsz", type=int, default=416, help="Tamaño de inferencia; menor suele ser más rápido")
    args = parser.parse_args()

    weights_path = Path(args.weights)
    if not weights_path.exists():
        raise FileNotFoundError(
            f"No se encontró el modelo: {weights_path}. Descarga best.pt y colócalo en app/weights/best.pt."
        )

    model = YOLO(str(weights_path))
    source = parse_source(args.source)
    capture = cv2.VideoCapture(source)

    if not capture.isOpened():
        raise RuntimeError(f"No se pudo abrir la cámara o video: {args.source}")

    # Limita la entrada de cámara para reducir el trabajo de lectura y visualización.
    capture.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    window = "EcoVision - presiona Q o Esc para salir"
    cv2.namedWindow(window)
    cv2.createTrackbar("Confianza %", window, int(args.conf * 100), 100, lambda _value: None)

    fps = 0.0
    previous_time = time.perf_counter()

    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break

            threshold = cv2.getTrackbarPos("Confianza %", window) / 100.0
            prediction = model.predict(
                frame, conf=threshold, imgsz=args.imgsz, verbose=False
            )[0]
            detections = prediction.boxes
            count = 0 if detections is None else len(detections)

            if detections is not None:
                for box in detections:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    class_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    names = prediction.names
                    label_name = names.get(class_id, str(class_id)) if isinstance(names, dict) else names[class_id]
                    label = f"{label_name} {confidence:.0%}"

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (45, 190, 95), 2)
                    cv2.putText(
                        frame, label, (x1, max(y1 - 8, 22)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (45, 190, 95), 2
                    )

            now = time.perf_counter()
            instant_fps = 1.0 / max(now - previous_time, 1e-6)
            fps = instant_fps if fps == 0 else 0.85 * fps + 0.15 * instant_fps
            previous_time = now

            cv2.rectangle(frame, (10, 10), (440, 48), (25, 35, 35), -1)
            cv2.putText(
                frame, f"Objetos: {count}   FPS: {fps:.1f}   Confianza: {threshold:.2f}",
                (20, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (255, 255, 255), 2
            )
            cv2.imshow(window, frame)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    finally:
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

