#!/bin/bash

# Aller dans le répertoire du script
cd "$(dirname "$0")" || exit

echo "🌱 SANCTUAIRE SYNC - Installation automatique"
echo ""

# Vérifier si les fichiers principaux existent
if [ ! -f "main.py" ] || [ ! -f "index.html" ] || [ ! -f "Lancer.sh" ]; then
    echo "📦 Téléchargement des fichiers manquants..."
    echo ""
    
    # Télécharger le ZIP depuis GitHub
    if command -v curl &> /dev/null; then
        curl -L "https://github.com/cypac05/sanctuaire-sync/archive/refs/heads/main.zip" -o /tmp/sanctuaire-sync.zip
    elif command -v wget &> /dev/null; then
        wget "https://github.com/cypac05/sanctuaire-sync/archive/refs/heads/main.zip" -O /tmp/sanctuaire-sync.zip
    else
        echo "❌ Impossible de télécharger (curl/wget manquant)"
        echo "   Veuillez cloner le dépôt : git clone https://github.com/cypac05/sanctuaire-sync.git"
        exit 1
    fi
    
    # Extraire les fichiers
    echo "📂 Extraction des fichiers..."
    unzip -q /tmp/sanctuaire-sync.zip -d /tmp/
    
    # Copier les fichiers manquants (sans écraser les existants)
    echo "📋 Installation des fichiers..."
    cp -n /tmp/sanctuaire-sync-main/* . 2>/dev/null || true
    cp -rn /tmp/sanctuaire-sync-main/SanctuaireSync.app . 2>/dev/null || true
    
    # Nettoyer
    rm -rf /tmp/sanctuaire-sync.zip /tmp/sanctuaire-sync-main
    
    echo "✅ Téléchargement terminé !"
    echo ""
fi

# Supprimer la quarantaine macOS
echo "🔓 Déblocage de l'application..."
xattr -dr com.apple.quarantine . 2>/dev/null || true

# Rendre les scripts exécutables
echo "⚙️ Configuration des permissions..."
chmod +x Lancer.sh 2>/dev/null || true
chmod +x launch_gui.py 2>/dev/null || true
chmod +x "SanctuaireSync.app/Contents/MacOS/SanctuaireSync" 2>/dev/null || true

# Vérifier Python
echo ""
if command -v python3 &> /dev/null; then
    echo "✅ Python trouvé: $(python3 --version)"
else
    echo "❌ Python 3 non trouvé. Veuillez installer Python depuis python.org"
    echo ""
    read -p "Appuyez sur Entrée pour continuer..."
    exit 1
fi

# Créer le dossier configs
mkdir -p configs

echo ""
echo "✅ Installation terminée !"
echo ""
echo "🚀 Lancement automatique dans 3 secondes..."
sleep 3

# Lancer l'application directement
exec ./Lancer.sh
