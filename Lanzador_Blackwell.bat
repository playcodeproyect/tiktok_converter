@echo off
title PANEL DE CONTROL BLACKWELL v1.5 - RTX 5070
color 0B

:menu
cls
echo ======================================================
echo          SISTEMA OPERATIVO BLACKWELL - PORTAL
echo ======================================================
echo  [1] Lanzar TikTok Converter (Motor Principal)
echo  [2] Lanzar Auto Subtitulador (Motor IA Whisper)
echo  [3] Sincronizar con GitHub (Push al Satelite)
echo  [4] Actualizar Dependencias (Pip Install)
echo  [5] Salir del Bunker
echo ======================================================
set /p opt="Seleccione una directiva: "

if %opt%==1 goto run_main
if %opt%==2 goto run_sub
if %opt%==3 goto github_sync
if %opt%==4 goto update_deps
if %opt%==5 goto exit

:run_main
echo [!] Activando Entorno Virtual...
call venv\Scripts\activate
echo [!] Iniciando TikTok Converter...
python main.py
pause
goto menu

:run_sub
echo [!] Activando Entorno Virtual...
call venv\Scripts\activate
echo [!] Iniciando Auto Subtitulador IA...
python auto_subtitulador.py
pause
goto menu

:github_sync
cls
echo ======================================================
echo           PROTOCOLO DE SINCRONIZACION GIT
echo ======================================================
set /p msg="Ingrese el mensaje del Commit: "
git add .
git commit -m "%msg%"
echo [!] Empujando datos al satelite GitHub...
git push origin main
echo [!] Sincronizacion completada.
pause
goto menu

:update_deps
echo [!] Instalando/Actualizando requerimientos...
call venv\Scripts\activate
pip install -r requirements.txt
pause
goto menu

:exit
echo [!] Cerrando sistemas Blackwell...
timeout /t 2 >nul
exit