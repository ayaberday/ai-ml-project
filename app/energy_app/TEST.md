# Guide de Test - Application Classification Énergétique

## 🚀 Étapes pour tester l'application

### 1. Installation (première fois uniquement)

```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement virtuel (Windows)
venv\Scripts\activate

# Installer Flask
pip install -r requirements.txt
```

### 2. Lancer l'application

```bash
python app.py
```

Vous devriez voir :
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 3. Ouvrir dans le navigateur

Ouvrez votre navigateur et allez à :
**http://127.0.0.1:5000**

### 4. Tester le formulaire

#### Test 1 : Vérifier l'affichage
- ✅ La page s'affiche correctement
- ✅ Le formulaire est visible avec tous les champs
- ✅ La section éthique IA est présente
- ✅ Le message de consentement est visible

#### Test 2 : Validation des champs
- ✅ Cliquez sur "Prédire" sans remplir les champs → Les champs doivent être marqués comme requis
- ✅ Remplissez tous les champs avec des valeurs numériques

#### Test 3 : Soumission du formulaire
Utilisez ces valeurs de test :

```
Surface au sol : 784.0
Surface des murs : 294.0
Surface du toit : 200.0
Surface vitrée : 110.0
Hauteur : 7.0
Compacité : 0.25
Orientation : 2.0
```

- ✅ Cliquez sur "Prédire"
- ✅ Le résultat "Classe énergétique : B" doit s'afficher
- ✅ Les données du formulaire sont conservées

#### Test 4 : Test avec différentes valeurs
Testez avec d'autres valeurs pour vérifier que le formulaire fonctionne toujours.

### 5. Vérifications à faire

- [ ] Le design est responsive (testez en réduisant la fenêtre)
- [ ] Tous les champs acceptent uniquement des nombres
- [ ] Le bouton "Prédire" change d'apparence au survol
- [ ] La section éthique IA est bien visible
- [ ] Le message de consentement est clair

### 6. Arrêter l'application

Dans le terminal, appuyez sur **Ctrl + C**

---

## 🐛 En cas de problème

**Erreur : "Flask not found"**
→ Vérifiez que l'environnement virtuel est activé et que Flask est installé

**Erreur : "Template not found"**
→ Vérifiez que le dossier `templates` existe et contient `index.html`

**Erreur : "Port already in use"**
→ Changez le port dans `app.py` : `app.run(debug=True, port=5001)`

**La page ne s'affiche pas**
→ Vérifiez que l'application tourne (regardez le terminal)
→ Vérifiez l'URL : http://127.0.0.1:5000

