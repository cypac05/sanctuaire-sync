# 🌱 Sanctuaire Non-OGM – Outil de Synchronisation Zenodo

Outil autonome et sécurisé pour sanctuariser vos collections de semences (Directus) sur la plateforme **Zenodo** (CERN). Il génère automatiquement des **DOI** (Digital Object Identifiers) et des fichiers de preuve horodatés pour établir une **antériorité incontestable** face aux brevets sur le vivant.

## ✨ Fonctionnalités

*   **Profils Nommés** : Sauvegardez plusieurs configurations (une par instance Directus) et passez de l'une à l'autre en un clic.
*   **Preuve d'Antériorité Juridique** : Chaque accession reçoit un DOI unique et inaltérable hébergé par le CERN.
*   **Fichier de Preuve Automatique** : Génération et upload d'un fichier texte contenant l'empreinte exacte des données à l'instant T.
*   **Synchronisation Bidirectionnelle** : Mise à jour automatique de votre base Directus avec les DOI et liens Zenodo.
*   **100% Local & Sécurisé** : L'outil s'exécute sur votre machine. Vos tokens et données sensibles ne transitent que vers Zenodo/Directus.
*   **Multi-Plateforme** : Compatible Windows, macOS et Linux.
*   **Zéro Configuration Complexe** : Installation automatique des dépendances au premier lancement.

---

## 🚀 Installation Ultra-Simple (1 clic)

### Prérequis : Python
**Vous devez avoir Python installé** :
*   📥 [Télécharger Python ici](https://www.python.org/downloads/)
*   ⚠️ **IMPORTANT (Windows)** : Cochez **"Add Python to PATH"** lors de l'installation.

### Installation
1.  Cliquez sur le bouton vert **`<> Code`** en haut de cette page → **`Download ZIP`**.
2.  **Extrayez** le dossier dans un emplacement approprié :
    - 🍎 **macOS** : `/Applications/appli perso/` ou votre dossier utilisateur (`~/sanctuaire-sync`)
    - 🪟 **Windows** : `C:\Program Files\` ou votre dossier utilisateur
    - ⚠️ **IMPORTANT (macOS)** : N'utilisez PAS le dossier "téléchargements" ou "Desktop/téléchargements" qui ont des restrictions de sécurité macOS empêchant l'exécution des applications.

3.  **Double-cliquez sur le fichier d'installation** :
    - 🪟 **Windows** : `INSTALLER.bat`
    - 🍎 **macOS** : `INSTALLER.command`

✨ **C'est tout !** L'installateur :
- Télécharge automatiquement les fichiers manquants si besoin
- Supprime le blocage de sécurité (macOS)
- Configure les permissions
- **Lance l'application directement dans votre navigateur**

🌐 L'application s'ouvre sur `http://localhost:8765`.

---

## 🛠️ Méthodes de lancement alternatives

### 🍎 macOS - Méthode recommandée (mode silencieux)
**Double-cliquez sur `SanctuaireSync.app`** pour lancer en arrière-plan sans fenêtre Terminal visible.
- L'application s'ouvre automatiquement dans votre navigateur
- Le serveur tourne en arrière-plan
- Aucune fenêtre Terminal visible
- Fermeture via le bouton **⏻ Fermer** dans l'interface web

### 🪟 Windows
Double-cliquez sur **`Lancer.bat`**.

### 🍎 macOS / 🐧 Linux (avec Terminal)
Double-cliquez sur **`Lancer.sh`** (ou dans un terminal : `./Lancer.sh`).

---

## 📖 Comment l'utiliser ?

Une fois l'interface ouverte dans votre navigateur :

1.  **Profils de configuration** :
    *   Créez un profil par instance Directus avec le bouton **`+ Nouveau`**.
    *   Sauvegardez votre configuration avec **`💾 Sauvegarder`** (les profils sont stockés localement dans le dossier `configs/`).
    *   Passez d'un profil à l'autre via le menu déroulant en haut de page.
2.  **Configuration Directus** :
    *   **URL** : L'adresse de votre instance (ex: `http://localhost:8058` ou `https://db.monsite.com`).
    *   **Token** : Votre token d'administration Directus (créé dans votre profil utilisateur).
2.  **Configuration Zenodo** :
    *   **URL** : `https://sandbox.zenodo.org` (pour tester) ou `https://zenodo.org` (pour la production).
    *   **Token** : Votre token d'application Zenodo (créé dans *Settings > Applications*).
3.  **Sélection des Données** :
    *   **Collection** : Le nom de la table dans Directus (ex: `Variete`, `Accessions`).
    *   **Champ Titre** : Le champ à utiliser comme nom principal (ex: `Nom`).
4.  **Lancement** :
    *   Cliquez sur **🚀 Lancer la Synchronisation**.
    *   Suivez la progression en temps réel dans la console.
    *   À la fin, vos items dans Directus auront un nouveau DOI et un lien vers la preuve publique.

> **Note** : L'outil ignore automatiquement les items qui possèdent déjà un DOI (champ `zenodo_doi` rempli).

---

## 🛑 Comment arrêter l'application ?

Vous avez **3 options** :

1. **Depuis l'interface web** (recommandé) : Cliquez sur le bouton **⏻ Fermer** en haut à droite de la page
2. **Fermer le navigateur** : Le serveur s'arrêtera automatiquement après 2 minutes d'inactivité
3. **Forcer l'arrêt** : Si une fenêtre Terminal est ouverte, fermez-la

---

## 🔒 Sécurité & Confidentialité

*   **Tokens & Profils** : Vos tokens API et configurations sont sauvegardés dans le dossier `configs/` sur votre machine. Ce dossier est exclu du dépôt Git (`.gitignore`) — vos informations sensibles ne sont jamais publiées.
*   **Données** : Aucune donnée n'est collectée par les développeurs de cet outil. Tout reste entre votre machine, votre instance Directus et Zenodo.
*   **Code Open Source** : Le code est auditable publiquement sur ce dépôt GitHub.

---

## 🛠️ Dépannage (FAQ)

**❌ L'application ne se lance pas (macOS uniquement)**
*   **Cause** : macOS bloque les applications téléchargées depuis Internet (protection Gatekeeper).
*   **Solution 1** : Ouvrez un terminal dans le dossier et tapez :
    ```bash
    xattr -dr com.apple.quarantine SanctuaireSync.app
    ```
*   **Solution 2** : Clic droit sur `SanctuaireSync.app` → **Ouvrir** → Confirmez en cliquant à nouveau sur **Ouvrir**.
*   **Solution 3** : Allez dans **Préférences Système** → **Confidentialité et sécurité** → Autorisez l'application bloquée.

**❌ Erreur : "Python n'est pas reconnu"**
*   Vous n'avez pas coché "Add Python to PATH" lors de l'installation. Désinstallez Python, réinstallez-le en cochant la case, et réessayez.

**❌ Erreur : "Port déjà utilisé"**
*   Une autre instance de l'application est déjà ouverte. Fermez la fenêtre terminal correspondante ou changez de port dans le code `main.py`.

**❌ Erreur : "Permission denied" (Zenodo)**
*   Votre token Zenodo n'a pas les droits suffisants. Vérifiez qu'il a bien les scopes `deposit:actions` et `deposit:write`.

**❌ Erreur : "CORS" ou connexion refusée**
*   Vérifiez que l'URL de votre Directus est correcte et accessible depuis votre navigateur.

---

## 📄 Licence

Ce projet est distribué sous licence **MIT**. Vous êtes libre de l'utiliser, le modifier et le distribuer pour vos propres projets de souveraineté semencière.

*Développé pour le projet Sanctuaire Non-OGM.*
