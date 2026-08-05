# 📝 Changelog - Sanctuaire Sync

## [1.1.0] - 2026-08-05

### ✨ Ajouté
- **TEST-WINDOWS.bat** : Script de diagnostic automatique pour vérifier la configuration système
- **DEPANNAGE-WINDOWS.md** : Guide complet de dépannage pour Windows avec solutions détaillées
- **LISEZ-MOI-WINDOWS.txt** : Guide simplifié en texte brut pour les utilisateurs Windows
- Fichier de log automatique `sanctuaire_debug.log` pour faciliter le débogage
- Messages d'erreur détaillés avec solutions dans les scripts BAT

### 🔧 Amélioré
- **INSTALLER.bat** : 
  - Meilleure gestion des erreurs avec messages clairs
  - Vérification de chaque étape d'installation
  - Instructions détaillées si Python n'est pas trouvé
  - Ouverture automatique de la page de téléchargement Python en cas d'erreur
  - Vérification de la création de l'environnement virtuel
  - Vérification de l'installation des dépendances

- **Lancer.bat** :
  - Création automatique d'un fichier de log (`sanctuaire_debug.log`)
  - Vérifications robustes de Python et de l'environnement virtuel
  - Messages d'erreur avec solutions suggérées
  - Démarrage du serveur en arrière-plan avec meilleure synchronisation
  - Attente de 5 secondes avant d'ouvrir le navigateur (évite les erreurs de timing)
  - Instructions détaillées affichées à l'utilisateur
  - Meilleure présentation visuelle

- **README.md** :
  - Section dédiée au dépannage Windows
  - Liens vers les nouveaux fichiers de support
  - Instructions plus claires pour Windows

### 🐛 Corrigé
- Problème de fenêtre qui se ferme immédiatement sous Windows
- Erreurs silencieuses lors de l'installation
- Navigateur qui s'ouvre avant que le serveur soit prêt
- Manque de feedback visuel pendant l'installation
- Messages d'erreur peu clairs pour les utilisateurs non techniques

### 📚 Documentation
- Guide de dépannage complet pour Windows
- Script de diagnostic automatique
- Guide simplifié pour débutants
- Logs automatiques pour faciliter le support

---

## [1.0.0] - Version initiale

### Fonctionnalités
- Synchronisation Directus vers Zenodo
- Génération automatique de DOI
- Interface web sur localhost:8765
- Support multi-profils
- Compatible Windows, macOS, Linux
- Scripts d'installation automatique

---

## 🔮 Prochaines améliorations prévues

- [ ] Installateur Windows (.exe) pour éviter les problèmes de Python
- [ ] Mode portable avec Python embarqué
- [ ] Interface pour choisir un port personnalisé
- [ ] Icône dans la barre des tâches Windows
- [ ] Détection automatique de Python même sans PATH
- [ ] Mode d'installation simplifié pour utilisateurs non techniques
