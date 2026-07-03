@echo off
chcp 65001 >nul
cls

echo ══════════════════════════════════════════════════════════
echo    🌱 SANCTUAIRE SYNC - Installation automatique
echo ══════════════════════════════════════════════════════════
echo.

REM Vérifier si les fichiers principaux existent
if not exist "main.py" (
    if not exist "index.html" (
        if not exist "Lancer.bat" (
            echo 📦 Téléchargement des fichiers manquants depuis GitHub...
            echo.
            
            REM Télécharger avec PowerShell
            powershell -Command "& {Invoke-WebRequest -Uri 'https://github.com/cypac05/sanctuaire-sync/archive/refs/heads/main.zip' -OutFile '%TEMP%\sanctuaire-sync.zip'}"
            
            echo 📂 Extraction des fichiers...
            powershell -Command "& {Expand-Archive -Path '%TEMP%\sanctuaire-sync.zip' -DestinationPath '%TEMP%\' -Force}"
            
            echo 📋 Installation des fichiers...
            xcopy "%TEMP%\sanctuaire-sync-main\*" "." /E /Y /Q >nul 2>&1
            
            REM Nettoyer
            del "%TEMP%\sanctuaire-sync.zip" >nul 2>&1
            rmdir /S /Q "%TEMP%\sanctuaire-sync-main" >nul 2>&1
            
            echo ✅ Téléchargement terminé !
            echo.
        )
    )
)

echo ⚙️  Configuration...
if not exist "configs" mkdir configs

REM Vérifier Python
echo.
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python non trouvé !
    echo    Veuillez installer Python depuis python.org
    echo    ⚠️  N'oubliez pas de cocher "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ %PYTHON_VERSION% trouvé !

echo.
echo ══════════════════════════════════════════════════════════
echo    ✅ Installation terminée !
echo ══════════════════════════════════════════════════════════
echo.
echo 🚀 Lancement automatique dans 3 secondes...
timeout /t 3 /nobreak >nul

REM Lancer l'application
start "" "Lancer.bat"
