@echo off
title TIKTOK CONVERTER - RTX 5070 EDITION
color 0B

echo ======================================================
echo          TIKTOK CONVERTER - MODO USUARIO
echo ======================================================

:: 1. Verificar si existe Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] Python no esta instalado en este sistema.
    echo Por favor, instala Python 3.10 o superior para continuar.
    pause
    exit
)

:: 2. Gestión Automática del Entorno Virtual (venv)
if not exist "venv\Scripts\activate.bat" (
    color 0E
    echo [!] Configurando búnker por primera vez...
    echo [!] Creando entorno virtual (esto puede tardar un momento)...
    python -m venv venv
    
    echo [!] Instalando librerias industriales desde requirements.txt...
    call venv\Scripts\activate
    pip install --upgrade pip
    pip install -r requirements.txt
    cls
    color 0B
    echo ======================================================
    echo          TIKTOK CONVERTER - CONFIGURACION LISTA
    echo ======================================================
)

:: 3. Activación y Lanzamiento Directo
echo [1/2] Activando nucleos de procesamiento...
call venv\Scripts\activate

echo [2/2] Iniciando Interfaz Blackwell sm_120...
python main.py

if %errorlevel% neq 0 (
    color 0C
    echo.
    echo [ALERTA] El programa se cerro con un error. 
    echo Revisa si tienes todas las librerias instaladas.
    pause
)