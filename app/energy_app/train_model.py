"""
Script to train and save the SVM model for energy classification.
This script follows the exact specifications from the project requirements.
"""

import numpy as np
import pandas as pd
import os
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, f1_score, classification_report, confusion_matrix
)

# Configuration
DATA_PATH = "energy-classification-project-model-evaluation/data/energy_dataset.csv"
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "svm_model.pkl")
RANDOM_STATE = 42
TEST_SIZE = 0.2

def train_model():
    """Train the SVM model according to project specifications."""
    
    print("=" * 60)
    print("Training SVM Model for Energy Classification")
    print("=" * 60)
    
    # Load dataset
    print(f"\n📊 Loading dataset from: {DATA_PATH}")
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}")
    
    df = pd.read_csv(DATA_PATH)
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nFirst few rows:")
    print(df.head())
    
    # Prepare data
    print("\n🔧 Preparing data...")
    X = df.drop(columns=["energy_class"])
    y = df["energy_class"]
    
    print(f"Features (X): {X.shape}")
    print(f"Target (y): {y.shape}")
    print(f"Class distribution:\n{y.value_counts().sort_index()}")
    
    # Split data
    print(f"\n✂️  Splitting data (test_size={TEST_SIZE}, random_state={RANDOM_STATE}, stratify=y)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y
    )
    
    print(f"Train: {X_train.shape}, Test: {X_test.shape}")
    
    # Create SVM Linear model with C=10 (as per project requirements)
    print("\n🤖 Creating SVM Linear model (kernel='linear', C=10)...")
    svm_model = Pipeline(steps=[
        ("scaler", StandardScaler()),
        ("svc", SVC(kernel="linear", C=10))
    ])
    
    # Train model
    print("🏋️  Training model...")
    svm_model.fit(X_train, y_train)
    print("✅ Model trained successfully!")
    
    # Evaluate model
    print("\n📈 Evaluating model...")
    y_pred = svm_model.predict(X_test)
    
    acc = accuracy_score(y_test, y_pred)
    f1_macro = f1_score(y_test, y_pred, average="macro")
    f1_weighted = f1_score(y_test, y_pred, average="weighted")
    
    print(f"\n=== Model Performance ===")
    print(f"Accuracy     : {acc:.4f}")
    print(f"F1-macro     : {f1_macro:.4f}")
    print(f"F1-weighted  : {f1_weighted:.4f}\n")
    
    print("Classification report:")
    print(classification_report(y_test, y_pred))
    
    cm = confusion_matrix(y_test, y_pred)
    print("\nConfusion Matrix:")
    print(cm)
    
    # Save model
    print(f"\n💾 Saving model to: {MODEL_PATH}")
    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(svm_model, MODEL_PATH)
    print("✅ Model saved successfully!")
    
    # Save feature names for later use
    feature_names_path = os.path.join(MODEL_DIR, "feature_names.pkl")
    joblib.dump(list(X.columns), feature_names_path)
    print(f"✅ Feature names saved to: {feature_names_path}")
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("=" * 60)
    
    return svm_model, X_test, y_test

if __name__ == "__main__":
    try:
        model, X_test, y_test = train_model()
    except Exception as e:
        print(f"\n❌ Error during training: {str(e)}")
        import traceback
        traceback.print_exc()

