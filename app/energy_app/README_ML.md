# Guide d'Intégration ML - Modèle SVM

Ce document explique comment entraîner et utiliser le modèle SVM pour la classification énergétique.

## 📋 Prérequis

1. Installer les dépendances ML :
```bash
pip install -r requirements.txt
```

Les dépendances incluent :
- `numpy` : Calculs numériques
- `pandas` : Manipulation de données
- `scikit-learn` : Machine Learning
- `joblib` : Sauvegarde des modèles

## 🚀 Entraînement du Modèle

### Étape 1 : Vérifier le dataset

Le dataset doit être présent à :
```
energy-classification-project-model-evaluation/data/energy_dataset.csv
```

### Étape 2 : Lancer l'entraînement

```bash
python train_model.py
```

Ce script va :
1. Charger le dataset
2. Diviser les données (train/test) avec `test_size=0.2`, `random_state=42`, `stratify=y`
3. Entraîner un modèle SVM linéaire avec `C=10` (selon les spécifications du projet)
4. Évaluer le modèle et afficher les métriques
5. Sauvegarder le modèle dans `models/svm_model.pkl`

### Étape 3 : Vérifier le modèle

Après l'entraînement, vous devriez voir :
- Le modèle sauvegardé dans `models/svm_model.pkl`
- Les noms des features dans `models/feature_names.pkl`
- Les métriques de performance (Accuracy, F1-score, etc.)

## 📊 Spécifications du Modèle

Le modèle respecte exactement les spécifications du projet :

- **Type** : SVM (Support Vector Machine)
- **Kernel** : `linear`
- **C** : `10` (optimisé via GridSearchCV)
- **Preprocessing** : StandardScaler dans une Pipeline
- **Split** : `test_size=0.2`, `random_state=42`, `stratify=y`
- **Features** : 
  - `surface_area` : Surface au sol (m²)
  - `wall_area` : Surface des murs (m²)
  - `roof_area` : Surface du toit (m²)
  - `glazing_area` : Surface vitrée (m²)
  - `height` : Hauteur (m)
  - `compactness` : Compacité
  - `orientation` : Orientation (degrés)

## 🎯 Mapping des Classes

Le modèle prédit des classes numériques (0, 1, 2) qui sont mappées aux classes énergétiques :

- **0 → A** : Meilleure classe énergétique (précision la plus élevée)
- **1 → B** : Classe énergétique moyenne
- **2 → C** : Classe énergétique la moins performante

## 🔄 Utilisation dans l'Application

Une fois le modèle entraîné, l'application Flask l'utilisera automatiquement :

1. Au démarrage, le `EnergyPredictor` charge le modèle depuis `models/svm_model.pkl`
2. Si le modèle est trouvé, il est utilisé pour les prédictions
3. Si le modèle n'est pas trouvé, l'application utilise un fallback heuristique

## 📈 Performance Attendue

Selon les résultats d'entraînement, le modèle devrait avoir :
- **Accuracy** : ~0.87 (87%)
- **F1-macro** : ~0.77
- **F1-weighted** : ~0.87

## 🛠️ Dépannage

### Le modèle n'est pas trouvé

Si vous voyez le message "Model file not found", vérifiez :
1. Que vous avez bien lancé `train_model.py`
2. Que le fichier `models/svm_model.pkl` existe
3. Que le chemin du dataset est correct dans `train_model.py`

### Erreur lors du chargement

Si le modèle ne se charge pas correctement :
1. Vérifiez que toutes les dépendances sont installées
2. Ré-entraînez le modèle avec `python train_model.py`
3. Vérifiez les permissions d'accès au fichier

## 📝 Notes

- Le modèle est entraîné une seule fois et réutilisé pour toutes les prédictions
- Les données ne sont pas stockées (conformément à l'éthique IA)
- Le modèle sert d'aide à la décision, pas de remplacement à l'expertise humaine

