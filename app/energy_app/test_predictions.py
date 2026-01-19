"""
Script de test pour vérifier que les prédictions sont exactes avec le dataset.
"""

import pandas as pd
import numpy as np
import os
import sys
from models.predictor import EnergyPredictor

# Chemin du dataset
DATA_PATH = "energy-classification-project-model-evaluation/data/energy_dataset.csv"

def test_predictions():
    """Test les prédictions avec des données réelles du dataset."""
    
    print("=" * 70)
    print("Test des Prédictions avec le Dataset")
    print("=" * 70)
    
    # Charger le dataset
    if not os.path.exists(DATA_PATH):
        print(f"❌ Dataset non trouvé à: {DATA_PATH}")
        return
    
    print(f"\n📊 Chargement du dataset: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    print(f"Dataset chargé: {df.shape[0]} lignes, {df.shape[1]} colonnes")
    
    # Initialiser le prédicteur
    print("\n🤖 Initialisation du prédicteur...")
    predictor = EnergyPredictor()
    
    if predictor.model is None:
        print("⚠️  Modèle ML non trouvé, utilisation du fallback heuristique")
        print("⚠️  Veuillez d'abord entraîner le modèle avec: python train_model.py")
    else:
        print("✅ Modèle ML chargé avec succès")
    
    # Tester avec les 10 premières lignes
    print("\n" + "=" * 70)
    print("Test avec les 10 premières lignes du dataset:")
    print("=" * 70)
    
    correct = 0
    total = 0
    
    for idx in range(min(10, len(df))):
        row = df.iloc[idx]
        
        # Préparer les données
        building_data = {
            'surface_area': float(row['surface_area']),
            'wall_area': float(row['wall_area']),
            'roof_area': float(row['roof_area']),
            'glazing_area': float(row['glazing_area']),
            'height': float(row['height']),
            'compactness': float(row['compactness']),
            'orientation': float(row['orientation'])
        }
        
        # Faire la prédiction
        predicted = predictor.predict(building_data)
        actual = int(row['energy_class'])
        
        # Vérifier
        is_correct = predicted == actual
        if is_correct:
            correct += 1
        total += 1
        
        status = "✅" if is_correct else "❌"
        
        print(f"\n{status} Ligne {idx + 1}:")
        print(f"   Données: surface={building_data['surface_area']:.2f}, "
              f"wall={building_data['wall_area']:.2f}, "
              f"roof={building_data['roof_area']:.2f}, "
              f"glazing={building_data['glazing_area']:.2f}, "
              f"height={building_data['height']:.6f}, "
              f"compactness={building_data['compactness']:.15f}, "
              f"orientation={building_data['orientation']:.0f}")
        print(f"   Prédit: {predicted}, Réel: {actual}")
    
    print("\n" + "=" * 70)
    print(f"Résultats: {correct}/{total} corrects ({correct/total*100:.1f}%)")
    print("=" * 70)
    
    # Afficher quelques exemples à tester dans l'application web
    print("\n" + "=" * 70)
    print("Exemples à tester dans l'application web:")
    print("=" * 70)
    
    for idx in range(min(5, len(df))):
        row = df.iloc[idx]
        print(f"\nExemple {idx + 1} (classe attendue: {int(row['energy_class'])}):")
        print(f"  Surface au sol: {row['surface_area']}")
        print(f"  Surface des murs: {row['wall_area']}")
        print(f"  Surface du toit: {row['roof_area']}")
        print(f"  Surface vitrée: {row['glazing_area']}")
        print(f"  Hauteur: {row['height']}")
        print(f"  Compacité: {row['compactness']}")
        print(f"  Orientation: {row['orientation']}")
        print(f"  → Classe attendue: {int(row['energy_class'])}")

if __name__ == "__main__":
    try:
        test_predictions()
    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()

