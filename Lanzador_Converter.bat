@echo off
setlocal
:: Asegurar que el script trabaje en su propia carpeta
cd /d "%~dp0"
title BLACKWELL CONVERTER v2.2 - RTX 5070
color 0B

echo ======================================================
echo          TIKTOK CONVERTER - RTX 5070 sm_120
echo ======================================================

:: 1. Verificar presencia de Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] Python no detectado. Instale Python 3.10 o superior.
    pause
    exit /b
)

:: 2. Crear venv si no existe
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Configurando sistema de video por primera vez...
    python -m venv venv
    
    echo [!] Activando entorno y descargando nucleos NVIDIA...
    call venv\Scripts\activate
    
    :: Inyeccion forzada de Blackwell sin parentesis conflictivos
    pip install torch torchvision --index-url https://download.pytorch.org/whl/nightly/cu128
    
    echo [!] Instalando complementos de interfaz y video...
    pip install -r requirements.txt
    cls
    color 0B
    echo ======================================================
    echo          TIKTOK CONVERTER - RTX 5070 sm_120
    echo ======================================================
)

:: 3. Activacion y Verificacion CUDA
call venv\Scripts\activate
python -c "import torch; exit(0 if torch.cuda.is_available() else 1)"
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] La GPU RTX 5070 no fue detectada por PyTorch.
    echo El sistema se instalo en modo CPU por error.
    pause
    exit /b
)

echo [OK] Nucleos Blackwell sm_120 activos.
echo [OK] Iniciando main.py...
python main.py
pause