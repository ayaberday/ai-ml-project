"""
Energy classification predictor module.
This module uses the trained SVM model to predict energy class.
"""

from typing import Dict, Optional
import os
import joblib
import numpy as np
import pandas as pd


class EnergyPredictor:
    """Predicts energy class based on building characteristics using SVM model."""
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the predictor.
        
        Args:
            model_path: Path to the saved SVM model. If None, tries default path.
        """
        if model_path is None:
            model_path = os.path.join("models", "svm_model.pkl")
        
        self.model_path = model_path
        self.model = None
        self.feature_names = None
        self._load_model()
    
    def _load_model(self):
        """Load the trained SVM model and feature names."""
        try:
            if os.path.exists(self.model_path):
                print(f"📦 Loading SVM model from: {self.model_path}")
                self.model = joblib.load(self.model_path)
                
                # Load feature names
                feature_names_path = os.path.join("models", "feature_names.pkl")
                if os.path.exists(feature_names_path):
                    self.feature_names = joblib.load(feature_names_path)
                    print(f"✅ Model loaded successfully with features: {self.feature_names}")
                else:
                    # Default feature order (must match training data)
                    self.feature_names = [
                        'surface_area', 'wall_area', 'roof_area', 'glazing_area',
                        'height', 'compactness', 'orientation'
                    ]
                    print(f"⚠️  Feature names file not found, using default order")
                    print(f"✅ Model loaded successfully")
            else:
                print(f"⚠️  Model file not found at {self.model_path}")
                print(f"⚠️  Falling back to heuristic prediction")
                self.model = None
        except Exception as e:
            print(f"⚠️  Error loading model: {str(e)}")
            print(f"⚠️  Falling back to heuristic prediction")
            self.model = None
    
    def predict(self, building_data: Dict[str, float]) -> int:
        """
        Predict energy class based on building characteristics.
        
        Args:
            building_data: Dictionary containing building characteristics:
                - surface_area: Surface au sol (m²)
                - wall_area: Surface des murs (m²)
                - roof_area: Surface du toit (m²)
                - glazing_area: Surface vitrée (m²)
                - height: Hauteur (m)
                - compactness: Compacité
                - orientation: Orientation (degrés)
        
        Returns:
            Energy class (0, 1, or 2) - numeric class from the model
        """
        # If model is loaded, use it
        if self.model is not None and self.feature_names is not None:
            try:
                # Prepare data in the correct order
                X = np.array([[building_data.get(feature, 0) for feature in self.feature_names]])
                
                # Make prediction
                prediction = self.model.predict(X)[0]
                
                # Return numeric class directly (0, 1, or 2)
                return int(prediction)
            except Exception as e:
                print(f"⚠️  Error in ML prediction: {str(e)}")
                print(f"⚠️  Falling back to heuristic prediction")
                # Fall through to heuristic
        
        # Fallback to heuristic if model not available
        return self._heuristic_predict(building_data)
    
    def _heuristic_predict(self, building_data: Dict[str, float]) -> int:
        """
        Fallback heuristic prediction (used when model is not available).
        
        Args:
            building_data: Dictionary containing building characteristics
        
        Returns:
            Energy class (0, 1, or 2) - numeric class
        """
        # Simple heuristic based on compactness and glazing ratio
        surface_area = building_data.get('surface_area', 0)
        wall_area = building_data.get('wall_area', 0)
        roof_area = building_data.get('roof_area', 0)
        glazing_area = building_data.get('glazing_area', 0)
        compactness = building_data.get('compactness', 0)
        
        # Calculate glazing ratio
        total_envelope = wall_area + roof_area
        if total_envelope > 0:
            glazing_ratio = glazing_area / total_envelope
        else:
            glazing_ratio = 0
        
        # Simple scoring
        score = 0
        
        # Compactness: higher is better (0-1 range)
        if compactness > 0.7:
            score += 2
        elif compactness > 0.5:
            score += 1
        
        # Glazing ratio: optimal around 0.2-0.3
        if 0.2 <= glazing_ratio <= 0.3:
            score += 1
        elif glazing_ratio > 0.5:
            score -= 1
        
        # Map score to numeric class (0, 1, or 2)
        if score >= 2:
            return 0  # Best class
        elif score >= 0:
            return 1  # Medium class
        else:
            return 2  # Worst class
