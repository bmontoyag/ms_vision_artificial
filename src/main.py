# -*- coding: utf-8 -*-
import cv2
import time
from src.config import (
    PLC_IP, PLC_RACK, PLC_SLOT, DB_NUMBER, ACK_TIMEOUT,
    CAM_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
    USE_ROI, ROI, SHOW_DEBUG, HEADLESS,
    MIN_AREA, EVENT_COOLDOWN_SEC,
    COLOR_CODE, COLOR_RANGES
)
from src.color_detector import ColorDetector
from src.plc_client import PLCClient


def open_camera(cam_index, width, height):
    cap = cv2.VideoCapture(cam_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    if not cap.isOpened():
        raise RuntimeError("No se pudo abrir la cámara.")
    return cap


def main():
    print("Iniciando demo visión + PLC...")
    # Cámara
    cap = open_camera(CAM_INDEX, FRAME_WIDTH, FRAME_HEIGHT)
    print("Cámara abierta.")

    # Detector
    detector = ColorDetector(
        color_ranges=COLOR_RANGES,
        use_roi=USE_ROI,
        roi=ROI,
        min_area=MIN_AREA
    )

    # PLC
    plc = PLCClient(PLC_IP, PLC_RACK, PLC_SLOT)
    print("Conectado al PLC.")

    last_event_ts = 0.0

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                continue

            color, area = detector.classify(frame)

            if SHOW_DEBUG and not HEADLESS:
                show = frame.copy()
                if USE_ROI and ROI:
                    x, y, w, h = ROI
                    cv2.rectangle(show, (x, y), (x+w, y+h), (255, 255, 0), 2)
                if color:
                    cv2.putText(show, f"{color} (area {area:.0f})",
                                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                                (0, 255, 0), 2)
                cv2.imshow("Vision Demo", show)
                if cv2.waitKey(1) & 0xFF == 27:  # ESC
                    break

            if color and area > MIN_AREA:
                now = time.time()
                if now - last_event_ts > EVENT_COOLDOWN_SEC:
                    code = COLOR_CODE.get(color, 0)
                    ack = plc.handshake_event(DB_NUMBER, code, ACK_TIMEOUT)
                    if not ack:
                        print("ADVERTENCIA: Ack no recibido del PLC en tiempo.")
                    else:
                        print(f"Evento enviado: {color} (code={code})")
                    last_event_ts = now

    except KeyboardInterrupt:
        pass
    finally:
        try:
            cap.release()
        except:
            pass
        try:
            plc.close()
        except:
            pass
        if SHOW_DEBUG and not HEADLESS:
            cv2.destroyAllWindows()
        print("Finalizado.")


if __name__ == "__main__":
    main()
