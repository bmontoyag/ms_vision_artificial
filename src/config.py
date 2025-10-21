# -*- coding: utf-8 -*-

# Configuración PLC (S7-1200)
PLC_IP = "192.168.0.1"   # Cambia a la IP real del PLC
PLC_RACK = 0
PLC_SLOT = 1
DB_NUMBER = 10           # DB_Vision = DB10
ACK_TIMEOUT = 1.0        # segundos para esperar Ack del PLC

# Layout DB (no optimizado en TIA):
# INT ColorCode      @ byte 0..1
# BYTE Flags         @ byte 2, bit0=ObjectReady (PC->PLC), bit1=Ack (PLC->PC)
# DINT ObjectID      @ byte 4..7 (opcional, no usado en demo)

# Cámara
CAM_INDEX = 0            # índice de cámara local (0 comúnmente)
FRAME_WIDTH = 1280       # intenta forzar resolución
FRAME_HEIGHT = 720
USE_ROI = True
ROI = (400, 200, 480, 320)  # x,y,w,h Ajusta a tu escena
SHOW_DEBUG = True
HEADLESS = False          # True para correr sin UI (servicio)

# Detección
MIN_AREA = 1500          # área mínima del contorno en píxeles
EVENT_COOLDOWN_SEC = 0.8 # evita múltiples eventos seguidos por el mismo tubo

# Mapa colores -> código para PLC
COLOR_CODE = {
    "rojo": 1,
    "verde": 2,
    "azul": 3,
    "amarillo": 4,
    "blanco": 5
}

# Rangos HSV por defecto (calibrar con calibrate_hsv.py)
# Nota: rojo se parte en 2 rangos por el wrap del hue
COLOR_RANGES = {
    "rojo":  [([0, 150, 100], [10, 255, 255])],
    "verde": [([35, 100, 100], [85, 255, 255])],
    "azul":  [([100, 150, 100], [130, 255, 255])],
    "amarillo": [([20, 150, 150], [30, 255, 255])],
    "blanco": [([0, 0, 200], [180, 50, 255])]
}
