
@echo off
setlocal
IF NOT EXIST .venv ( 
  echo Creating virtual environment...
  python -m venv .venv
)
call .venv\Scriptsctivate
pip install -r requirements.txt
python -m src.main
endlocal
