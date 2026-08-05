@echo off
chcp 65001 >nul
cls

echo ═══════════════════════════════════════════════════════════════
echo    🔍 SANCTUAIRE SYNC - Diagnostic Windows
echo ═══════════════════════════════════════════════════════════════
echo.
echo Ce script va vérifier que votre système est prêt pour l'application.
echo.
echo ═══════════════════════════════════════════════════════════════
echo.

set ERROR_COUNT=0

:: TEST 1: Python
echo [1/6] 🐍 Test Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo     ❌ ÉCHEC: Python n'est pas installé ou pas dans le PATH
    echo        Solution: Installez Python depuis python.org
    echo        IMPORTANT: Cochez "Add Python to PATH"
    set /a ERROR_COUNT+=1
) else (
    for /f "tokens=*" %%i in ('python --version') do (
        echo     ✅ OK: %%i détecté
    )
)
echo.

:: TEST 2: pip
echo [2/6] 📦 Test pip ^(gestionnaire de paquets^)...
pip --version >nul 2>&1
if errorlevel 1 (
    echo     ❌ ÉCHEC: pip n'est pas disponible
    echo        Solution: Réinstallez Python
    set /a ERROR_COUNT+=1
) else (
    for /f "tokens=*" %%i in ('pip --version') do (
        echo     ✅ OK: pip disponible
    )
)
echo.

:: TEST 3: Environnement virtuel
echo [3/6] 🔧 Test environnement virtuel...
if exist "venv" (
    echo     ✅ OK: Environnement virtuel présent
) else (
    echo     ⚠️  INFO: Environnement virtuel absent
    echo        Action: INSTALLER.bat va le créer automatiquement
)
echo.

:: TEST 4: Fichiers principaux
echo [4/6] 📄 Test fichiers de l'application...
if exist "main.py" (
    if exist "index.html" (
        if exist "requirements.txt" (
            echo     ✅ OK: Tous les fichiers principaux présents
        ) else (
            echo     ❌ ÉCHEC: requirements.txt manquant
            set /a ERROR_COUNT+=1
        )
    ) else (
        echo     ❌ ÉCHEC: index.html manquant
        set /a ERROR_COUNT+=1
    )
) else (
    echo     ❌ ÉCHEC: main.py manquant
    echo        Solution: Retéléchargez l'application complète
    set /a ERROR_COUNT+=1
)
echo.

:: TEST 5: Port 8765
echo [5/6] 🌐 Test disponibilité du port 8765...
netstat -ano | findstr :8765 >nul 2>&1
if errorlevel 1 (
    echo     ✅ OK: Port 8765 disponible
) else (
    echo     ⚠️  AVERTISSEMENT: Le port 8765 est déjà utilisé
    echo        Le serveur pourrait ne pas démarrer
    echo        Solution: Fermez l'autre programme ou changez le port
    set /a ERROR_COUNT+=1
)
echo.

:: TEST 6: Connexion internet
echo [6/6] 🌍 Test connexion internet...
ping -n 1 8.8.8.8 >nul 2>&1
if errorlevel 1 (
    echo     ⚠️  AVERTISSEMENT: Pas de connexion internet détectée
    echo        L'installation des dépendances nécessite internet
) else (
    echo     ✅ OK: Connexion internet active
)
echo.

:: RÉSUMÉ
echo ═══════════════════════════════════════════════════════════════
echo    📊 RÉSUMÉ DU DIAGNOSTIC
echo ═══════════════════════════════════════════════════════════════
echo.

if %ERROR_COUNT% EQU 0 (
    echo ✅ TOUT EST OK! Vous pouvez lancer l'application.
    echo.
    echo 🚀 Pour installer: Double-cliquez sur INSTALLER.bat
    echo 🚀 Pour lancer:    Double-cliquez sur Lancer.bat
) else (
    echo ❌ %ERROR_COUNT% problème^(s^) détecté^(s^)
    echo.
    echo 📖 Consultez DEPANNAGE-WINDOWS.md pour les solutions détaillées
    echo.
    echo Actions recommandées:
    echo 1. Installez Python depuis https://www.python.org/downloads/
    echo    ^(Cochez "Add Python to PATH"^)
    echo 2. Relancez ce script pour vérifier
    echo 3. Lancez INSTALLER.bat
)

echo.
echo ═══════════════════════════════════════════════════════════════
echo.

:: Informations système
echo 💻 Informations système:
echo    - OS: %OS%
echo    - Utilisateur: %USERNAME%
echo    - Dossier: %CD%
echo.

pause
