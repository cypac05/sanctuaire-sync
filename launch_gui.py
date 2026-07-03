#!/usr/bin/env python3
"""
Lanceur GUI pour Sanctuaire Sync
Affiche une petite notification et lance le serveur en arrière-plan
"""
import os
import sys
import subprocess
import time
from pathlib import Path

def show_notification(title, message, sound=False):
    """Affiche une notification macOS native"""
    cmd = f'display notification "{message}" with title "{title}"'
    if sound:
        cmd += ' sound name "Glass"'
    subprocess.run(['osascript', '-e', cmd], check=False, capture_output=True)

def show_dialog(message, buttons=None):
    """Affiche une boîte de dialogue macOS"""
    if buttons is None:
        buttons = ["OK"]
    buttons_str = ', '.join([f'"{b}"' for b in buttons])
    cmd = f'display dialog "{message}" buttons {{{buttons_str}}} default button 1'
    try:
        result = subprocess.run(['osascript', '-e', cmd], 
                              capture_output=True, text=True, check=False)
        return result.returncode == 0
    except:
        return False

def setup_venv():
    """Crée et configure l'environnement virtuel si nécessaire"""
    project_dir = Path(__file__).parent
    venv_dir = project_dir / "venv"
    requirements_file = project_dir / "requirements.txt"
    
    # Créer le venv s'il n'existe pas
    if not venv_dir.exists():
        show_notification("Sanctuaire Sync", "Configuration initiale en cours...")
        try:
            subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], 
                         check=True, capture_output=True, timeout=30)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            show_dialog(f"❌ Erreur création environnement\\n\\n{str(e)}", ["OK"])
            return None
    
    # Chemin vers le Python du venv
    python_venv = venv_dir / "bin" / "python3"
    if not python_venv.exists():
        python_venv = venv_dir / "bin" / "python"
    
    # Vérifier si les packages sont installés
    try:
        subprocess.run([str(python_venv), "-c", "import uvicorn"], 
                      check=True, capture_output=True, timeout=5)
        return python_venv
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        # Installer les packages
        show_notification("Sanctuaire Sync", "Installation des dépendances...")
        try:
            subprocess.run([str(python_venv), "-m", "pip", "install", "-q", 
                          "-r", str(requirements_file)], 
                         check=True, capture_output=True, timeout=120)
            return python_venv
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
            # Plus d'erreur bloquante - on continue
            show_notification("Sanctuaire Sync", "⚠️ Problème d'installation - lancement quand même...")
            return python_venv

def main():
    # Vérifier Python version
    if sys.version_info < (3, 8):
        show_dialog(f"⚠️ Python 3.8+ requis\\n\\nVersion actuelle : {sys.version_info.major}.{sys.version_info.minor}", ["OK"])
        sys.exit(1)
    
    # Créer le dossier configs
    configs_dir = Path(__file__).parent / "configs"
    configs_dir.mkdir(exist_ok=True)
    
    # Configurer l'environnement virtuel
    python_venv = setup_venv()
    if not python_venv:
        sys.exit(1)
    
    # Lancer le serveur
    main_py = Path(__file__).parent / "main.py"
    
    try:
        # Notification de démarrage
        show_notification("Sanctuaire Sync", "Démarrage du serveur...")
        
        # Ouvrir le navigateur après 2 secondes (en arrière-plan)
        subprocess.Popen([
            'bash', '-c',
            'sleep 2 && open http://localhost:8765'
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Notification de succès
        show_notification("Sanctuaire Sync", "✅ Serveur démarré", sound=True)
        
        # Lancer le serveur avec le Python du venv (mode silencieux)
        # Le serveur s'arrêtera quand l'utilisateur clique sur le bouton "Fermer"
        subprocess.run([str(python_venv), "-m", "uvicorn", "main:app", 
                       "--host", "0.0.0.0", "--port", "8765", "--log-level", "warning"],
                      cwd=str(Path(__file__).parent),
                      check=True,
                      stdout=subprocess.DEVNULL,
                      stderr=subprocess.PIPE)
        
    except KeyboardInterrupt:
        show_notification("Sanctuaire Sync", "Serveur arrêté")
    
    except subprocess.CalledProcessError:
        # Arrêt normal via le bouton Fermer
        show_notification("Sanctuaire Sync", "Serveur arrêté")
    
    except Exception as e:
        show_notification("Sanctuaire Sync", f"Erreur: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
