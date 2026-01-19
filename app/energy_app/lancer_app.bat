@echo off
echo ========================================
echo   Lancement de l'application Flask
echo ========================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat
echo.
echo Environnement virtuel active.
echo.
echo Demarrage de l'application...
echo.
echo Accedez a : http://127.0.0.1:5000
echo.
echo Appuyez sur Ctrl+C pour arreter l'application
echo ========================================
echo.

python app.py

pause

