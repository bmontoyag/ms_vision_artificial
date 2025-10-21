
### Vision + PLC Demo (S7-1200) con OpenCV — Windows

Esta demo detecta colores con la cámara local (webcam) y envía eventos a un PLC S7‑1200 usando python-snap7 (protocolo S7). Esta guía está adaptada para Windows.

#### Requisitos (Windows)
- Windows 10/11 64-bit
- Python 3.10 o 3.11 (marcar "Add python.exe to PATH" durante la instalación)
  - Descarga: https://www.python.org/downloads/
- NPcap (modo compatible WinPcap)
  - Descarga: https://nmap.org/npcap/
  - Marca la opción "Install Npcap in WinPcap API-compatible Mode" durante la instalación.
- (Opcional) VS Code: https://code.visualstudio.com/
- TIA Portal (para configurar el PLC)

python-snap7 trae bindings; no necesitas instalar separadamente la DLL si usas el wheel oficial. Si tienes problemas, revisa que tu firewall permita conexiones salientes a la IP del PLC.

#### Preparación del proyecto
1) Abre PowerShell en la carpeta del proyecto `vision-plc-demo`.
2) Crea y activa un entorno virtual:
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
3) Instala dependencias:
```
pip install -r requirements.txt
```
- Si hay error con OpenCV, prueba una versión estable: `pip install opencv-python==4.9.0.80`

#### Configuración
Edita `src/config.py`:
- `PLC_IP = "<IP_de_tu_S7_1200>"`
- Ajusta `ROI`, `MIN_AREA`, `HEADLESS`, `SHOW_DEBUG` a tu preferencia.
- Si la cámara no abre con `CAM_INDEX=0`, prueba 1 o 2.

Configuración en TIA Portal (S7‑1200):
- Crea un DB (p. ej., DB10) con "Optimized block access" DESACTIVADO.
- Layout esperado:
  - INT `ColorCode` en bytes 0..1
  - BYTE `Flags` en byte 2: bit0 `ObjectReady` (PC→PLC), bit1 `Ack` (PLC→PC)
  - DINT `ObjectID` en bytes 4..7 (opcional)
- Handshake en el PLC:
  - Si `ObjectReady=1` y hay flanco, leer `ColorCode`, encolar evento y poner `Ack=1`.
  - Cuando `ObjectReady=0`, bajar `Ack=0`.
- La lógica de expulsión la programas según tu distancia/velocidad.

#### Ejecutar demo (PowerShell)
- Calibrar HSV:
```
python -m src.calibrate_hsv
```
  - Ajusta sliders hasta aislar el color y presiona ESC; copia el rango impreso a `src/config.py`.

- Correr la demo con interfaz (ventanas):
```
python -m src.main
```

#### Ejecutar desde VS Code (Windows)
1) Abre la carpeta `vision-plc-demo` en VS Code.
2) Selecciona el intérprete: `Ctrl+Shift+P` → "Python: Select Interpreter" → `.venv\Scripts\python.exe`.
3) Usa los lanzadores de `.vscode/launch.json`:
   - "Run Demo (UI)"
   - "Calibrate HSV"

#### Solución de problemas
- Cámara ocupada: cierra otras apps (Teams/Zoom) que usen la webcam.
- Conexión PLC:
  - Verifica IP del PLC y que PC/PLC estén en la misma subred.
  - Desactiva temporalmente el firewall de Windows o crea una regla para permitir `python.exe` saliente a la IP del PLC.
  - S7‑1200 suele ser `rack=0`, `slot=1`.
- Si ves latencia elevada, baja la resolución (`FRAME_WIDTH/HEIGHT`) o limita FPS.

#### Uso de cámara Basler en Windows (opcional)
- Instala Basler pylon y `pypylon`.
- Cambia la captura en `src/main.py` por pypylon (RetrieveResult + ImageFormatConverter BGR8).
- Mantén el resto del flujo igual.

