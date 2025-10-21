# -*- coding: utf-8 -*-
import cv2
import numpy as np
from src.config import CAM_INDEX, FRAME_WIDTH, FRAME_HEIGHT, USE_ROI, ROI

def open_camera(cam_index, width, height):
    cap = cv2.VideoCapture(cam_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    if not cap.isOpened():
        raise RuntimeError("No se pudo abrir la cámara.")
    return cap

def nothing(x):
    pass

def main():
    cap = open_camera(CAM_INDEX, FRAME_WIDTH, FRAME_HEIGHT)

    cv2.namedWindow('Trackbars')
    # Hue 0-179, Sat 0-255, Val 0-255
    cv2.createTrackbar('H_low', 'Trackbars', 0, 179, nothing)
    cv2.createTrackbar('S_low', 'Trackbars', 0, 255, nothing)
    cv2.createTrackbar('V_low', 'Trackbars', 0, 255, nothing)
    cv2.createTrackbar('H_high', 'Trackbars', 179, 179, nothing)
    cv2.createTrackbar('S_high', 'Trackbars', 255, 255, nothing)
    cv2.createTrackbar('V_high', 'Trackbars', 255, 255, nothing)

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                continue

            if USE_ROI and ROI:
                x, y, w, h = ROI
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255,255,0), 2)
                roi_img = frame[y:y+h, x:x+w]
            else:
                roi_img = frame

            hsv = cv2.cvtColor(cv2.GaussianBlur(roi_img, (5,5), 0), cv2.COLOR_BGR2HSV)

            hL = cv2.getTrackbarPos('H_low', 'Trackbars')
            sL = cv2.getTrackbarPos('S_low', 'Trackbars')
            vL = cv2.getTrackbarPos('V_low', 'Trackbars')
            hH = cv2.getTrackbarPos('H_high', 'Trackbars')
            sH = cv2.getTrackbarPos('S_high', 'Trackbars')
            vH = cv2.getTrackbarPos('V_high', 'Trackbars')

            lower = np.array([hL, sL, vL], dtype=np.uint8)
            upper = np.array([hH, sH, vH], dtype=np.uint8)

            mask = cv2.inRange(hsv, lower, upper)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))

            area = cv2.countNonZero(mask)
            cv2.putText(roi_img, f"Area: {area}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            cv2.imshow('Frame', frame)
            cv2.imshow('Mask', mask)

            key = cv2.waitKey(1) & 0xFF
            if key == 27:
                # Imprime los rangos para pegarlos en config.py
                print("Rango recomendado (copiar a config.py):")
                print(f"[{list(lower)}, {list(upper)}]")
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
