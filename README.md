
### Vision + PLC Demo (S7-1200) con OpenCV

Guías disponibles:
- Linux: ver este README.
- Windows: ver `README_Windows.md`.

#### Requisitos (Linux)
- Python 3.10/3.11
- `sudo apt-get update && sudo apt-get install -y libgl1 libsnap7-1`
- venv recomendado

#### Pasos rápidos (Linux)
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m src.calibrate_hsv
python -m src.main
```

Para Windows, usa `README_Windows.md` o los scripts `run_demo.bat` y `run_calibrate.bat`.
