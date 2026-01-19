# Application de Classification Énergétique

Application web Flask pour estimer la classe énergétique d'un bâtiment.

## Installations

1. Créer un environnement virtuel :
```bash
python -m venv venv
```

2. Activer l'environnement virtuel :
```bash
# Sur Windows
venv\Scripts\activate

# Sur Linux/Mac
source venv/bin/activate
```

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

L'application sera accessible à l'adresse : http://127.0.0.1:5000

## Structure du projet

```
energy_app/
├── app.py                 # Application Flask principale
├── requirements.txt       # Dépendances Python
├── templates/
│   └── index.html        # Page web principale
└── static/
    └── style.css         # Styles CSS
```

## Fonctionnalités

- Formulaire avec 7 champs numériques pour les caractéristiques du bâtiment
- Prédiction simulée de la classe énergétique (prête pour intégration ML)
- Section éthique IA avec transparence sur l'utilisation des données
- Message de consentement RGPD
- Interface moderne et responsive

## Éthique IA

L'application respecte les principes d'éthique IA :
- Aucune donnée personnelle collectée
- Aucun stockage des données
- Le modèle est une aide à la décision
- La décision finale appartient à l'utilisateur et doit être validée par un expert

