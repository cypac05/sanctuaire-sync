# 🔧 Guide de Dépannage Windows - Sanctuaire Sync

## ❌ Problème: L'application ne s'ouvre pas après double-clic sur INSTALLER.bat

### Solution 1: Python n'est pas installé ou pas dans le PATH

**Symptômes:**
- Une fenêtre noire s'ouvre puis se ferme immédiatement
- Message d'erreur "Python non trouvé"

**Solution:**

1. **Téléchargez Python:**
   - Allez sur https://www.python.org/downloads/
   - Téléchargez la dernière version Python 3.x (ex: 3.11.x ou 3.12.x)

2. **Installation CRITIQUE:**
   - ⚠️ **IMPORTANT**: Lors de l'installation, **COCHEZ LA CASE** en bas:
     ```
     ☑️ Add Python to PATH
     ```
   - Si vous oubliez cette étape, Python ne fonctionnera pas!

3. **Vérifier l'installation:**
   - Ouvrez une nouvelle fenêtre de commandes (CMD)
   - Tapez: `python --version`
   - Vous devriez voir: `Python 3.x.x`

4. **Relancez INSTALLER.bat**

---

### Solution 2: Vérification manuelle pas à pas

1. **Ouvrez une invite de commandes** (touche Windows + R, tapez `cmd`, Enter)

2. **Allez dans le dossier de l'application:**
   ```cmd
   cd "C:\chemin\vers\sanctuaire-sync-main"
   ```
   (Remplacez par le chemin réel où vous avez extrait le ZIP)

3. **Vérifiez Python:**
   ```cmd
   python --version
   ```
   - ✅ Si vous voyez `Python 3.x.x` → Passez à l'étape 4
   - ❌ Si erreur → Installez Python (voir Solution 1)

4. **Créez l'environnement virtuel:**
   ```cmd
   python -m venv venv
   ```

5. **Activez l'environnement:**
   ```cmd
   venv\Scripts\activate.bat
   ```
   - Vous devriez voir `(venv)` devant votre prompt

6. **Installez les dépendances:**
   ```cmd
   pip install -r requirements.txt
   ```
   - Attendez que toutes les bibliothèques s'installent (peut prendre 1-2 minutes)

7. **Lancez l'application:**
   ```cmd
   python main.py
   ```

8. **Ouvrez votre navigateur:**
   - Allez sur http://localhost:8765

---

### Solution 3: Le port 8765 est déjà utilisé

**Symptôme:**
- Message d'erreur sur le port 8765

**Solution:**

1. **Trouvez quel programme utilise le port:**
   ```cmd
   netstat -ano | findstr :8765
   ```

2. **Fermez le programme** qui utilise ce port

3. **Ou modifiez le port dans main.py:**
   - Ouvrez `main.py` avec un éditeur de texte
   - Tout à la fin du fichier, changez:
     ```python
     uvicorn.run(app, host="0.0.0.0", port=8765)
     ```
     en:
     ```python
     uvicorn.run(app, host="0.0.0.0", port=8766)
     ```
   - Sauvegardez et relancez

---

### Solution 4: Problème de permissions / Antivirus

**Symptômes:**
- L'installation échoue sans raison claire
- "Accès refusé" ou "Permission denied"

**Solution:**

1. **Désactivez temporairement l'antivirus** pendant l'installation
2. **Exécutez en tant qu'administrateur:**
   - Clic droit sur `INSTALLER.bat`
   - Choisir "Exécuter en tant qu'administrateur"
3. **Déplacez le dossier** vers un emplacement sans restrictions:
   - Recommandé: `C:\Users\VotreNom\sanctuaire-sync`
   - Évitez: `C:\Program Files\` (trop de restrictions)

---

### Solution 5: Erreur d'encodage ou caractères bizarres

**Symptôme:**
- Caractères bizarres affichés dans la console

**Solution:**
- C'est juste visuel, l'application fonctionne normalement
- Les scripts utilisent UTF-8 pour afficher des emojis

---

## 📋 Logs de débogage

Le fichier `sanctuaire_debug.log` est créé automatiquement et contient:
- Toutes les étapes d'exécution
- Les erreurs détaillées
- Les versions de Python et des bibliothèques

**Pour voir le log:**
```cmd
notepad sanctuaire_debug.log
```

---

## 🆘 Support

Si aucune solution ne fonctionne:

1. **Collectez ces informations:**
   - Version de Windows (Win 10 / 11)
   - Résultat de `python --version`
   - Contenu de `sanctuaire_debug.log`
   - Message d'erreur exact

2. **Créez une issue sur GitHub** avec ces informations

---

## ✅ Checklist de vérification rapide

- [ ] Python 3.8+ installé
- [ ] Option "Add Python to PATH" cochée lors de l'installation Python
- [ ] Le dossier est dans un emplacement avec droits d'écriture
- [ ] Pas d'antivirus bloquant l'exécution
- [ ] Le port 8765 est libre
- [ ] Connexion internet active (pour installer les dépendances)

---

## 🔄 Réinitialisation complète

Si tout échoue, réinitialisation complète:

1. **Supprimez le dossier `venv`**
2. **Supprimez le fichier `sanctuaire_debug.log`**
3. **Relancez `INSTALLER.bat`**

---

## 📞 Commandes utiles

**Vérifier Python:**
```cmd
python --version
pip --version
```

**Vérifier les dépendances installées:**
```cmd
pip list
```

**Réinstaller une dépendance:**
```cmd
pip install --force-reinstall fastapi uvicorn
```

**Vérifier si le serveur tourne:**
```cmd
netstat -ano | findstr :8765
```
