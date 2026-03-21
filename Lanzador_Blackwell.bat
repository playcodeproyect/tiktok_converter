@echo off
title BLACKWELL SUBTITLER - EMERGENCY REPAIR
color 0B

:: Asegurar que el script corra en la carpeta donde esta guardado
cd /d "%~dp0"

echo ======================================================
echo          SISTEMA DE SUBTITULADO IA - BLACKWELL
echo ======================================================

:: 1. Verificar si Python existe
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] Python no esta instalado o no esta en el PATH.
    echo Por favor, instala Python 3.10+ y marca "Add to PATH".
    pause
    exit
)

:: 2. Crear venv si no existe
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Entorno virtual no detectado. Iniciando construccion...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] No se pudo crear el venv. Revisa permisos de disco.
        pause
        exit
    )
    
    echo [!] Entorno creado. Instalando dependencias de IA...
    call venv\Scripts\activate
    python -m pip install --upgrade pip
    
    :: Verificar si existe el manifiesto
    if exist "requirements.txt" (
        pip install -r requirements.txt
    ) else (
        echo [!] Alerta: No se encontro requirements.txt. 
        echo Instalando paquetes basicos de emergencia...
        pip install openai-whisper opencv-python setuptools-rust
    )
    cls
    color 0B
)

:: 3. Lanzamiento del Motor
echo [1/2] Activando nucleos Blackwell sm_120...
call venv\Scripts\activate

echo [2/2] Iniciando auto_subtitulador.py...
python auto_subtitulador.py

:: Si el programa falla, no cerrar la ventana para ver el error
if %errorlevel% neq 0 (
    color 0C
    echo.
    echo [ALERTA] El motor IA se detuvo inesperadamente.
    pause
)