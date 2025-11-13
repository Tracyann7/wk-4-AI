"""
Task 3: Predictive Analytics - Executable Script Version
This script runs the ML model and generates results without Jupyter
"""

import warnings
warnings.filterwarnings('ignore')

print("="*60)
print(" "*15 + "TASK 3: PREDICTIVE ANALYTICS")
print("="*60)
print("\nInitializing...")

# Import required libraries
try:
    import pandas as pd
    import numpy as np
    from sklearn.datasets import load_breast_cancer
    from sklearn.model_selection import train_test_split, cross_val_score
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
        confusion_matrix,
        classification_report
    )
    print("[OK] All libraries imported successfully")
except ImportError as e:
    print(f"[ERROR] Missing library: {e}")
    print("Please run: pip install pandas numpy scikit-learn matplotlib seaborn")
    exit(1)

np.random.seed(42)

# Load dataset
print("\n" + "="*60)
print("LOADING DATASET")
print("="*60)
data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

print(f"Dataset shape: {df.shape}")
print(f"Features: {len(data.feature_names)}")
print(f"Samples: {len(df)}")

# Create priority labels
print("\n" + "="*60)
print("CREATING PRIORITY LABELS")
print("="*60)

def assign_priority(row):
    if row['target'] == 0:  # Malignant
        if row['mean radius'] > 17:
            return 'high'
        else:
            return 'medium'
    else:  # Benign
        if row['mean radius'] < 12:
            return 'low'
        else:
            return 'medium'

df['priority'] = df.apply(assign_priority, axis=1)
priority_mapping = {'low': 0, 'medium': 1, 'high': 2}
df['priority_numeric'] = df['priority'].map(priority_mapping)

print("Priority Distribution:")
print(df['priority'].value_counts().sort_index())

# Prepare features and target
features = df.drop(['target', 'priority', 'priority_numeric'], axis=1)
target = df['priority_numeric']

print(f"\nFeatures: {features.shape[1]}")
print(f"Samples: {features.shape[0]}")

# Train-test split
print("\n" + "="*60)
print("SPLITTING DATA")
print("="*60)
X_train, X_test, y_train, y_test = train_test_split(
    features,
    target,
    test_size=0.2,
    random_state=42,
    stratify=target
)

print(f"Training set: {X_train.shape}")
print(f"Testing set: {X_test.shape}")

# Feature scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("[OK] Features scaled successfully")

# Train model
print("\n" + "="*60)
print("TRAINING RANDOM FOREST MODEL")
print("="*60)

rf_classifier = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

rf_classifier.fit(X_train_scaled, y_train)
print(f"[OK] Model trained with {rf_classifier.n_estimators} trees")

# Cross-validation
print("\n" + "="*60)
print("CROSS-VALIDATION")
print("="*60)
cv_scores = cross_val_score(rf_classifier, X_train_scaled, y_train, cv=5)
print(f"CV Scores: {cv_scores}")
print(f"Mean CV Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

# Make predictions
y_train_pred = rf_classifier.predict(X_train_scaled)
y_test_pred = rf_classifier.predict(X_test_scaled)

# Calculate metrics
train_accuracy = accuracy_score(y_train, y_train_pred)
train_f1 = f1_score(y_train, y_train_pred, average='weighted')

test_accuracy = accuracy_score(y_test, y_test_pred)
test_precision = precision_score(y_test, y_test_pred, average='weighted')
test_recall = recall_score(y_test, y_test_pred, average='weighted')
test_f1 = f1_score(y_test, y_test_pred, average='weighted')

# Display results
print("\n" + "="*60)
print("MODEL PERFORMANCE METRICS")
print("="*60)

print("\nTraining Set Performance:")
print(f"  Accuracy:  {train_accuracy:.4f} ({train_accuracy*100:.2f}%)")
print(f"  F1-Score:  {train_f1:.4f}")

print("\nTest Set Performance:")
print(f"  Accuracy:  {test_accuracy:.4f} ({test_accuracy*100:.2f}%)")
print(f"  Precision: {test_precision:.4f}")
print(f"  Recall:    {test_recall:.4f}")
print(f"  F1-Score:  {test_f1:.4f}")

overfit_diff = train_accuracy - test_accuracy
print(f"\nOverfitting Analysis:")
print(f"  Training-Test Accuracy Difference: {overfit_diff:.4f}")
if overfit_diff < 0.05:
    print("  [OK] Model generalizes well (minimal overfitting)")
elif overfit_diff < 0.10:
    print("  [WARNING] Slight overfitting detected")
else:
    print("  [ERROR] Significant overfitting")

# Classification report
print("\n" + "="*60)
print("DETAILED CLASSIFICATION REPORT")
print("="*60)
print(classification_report(
    y_test,
    y_test_pred,
    target_names=['Low Priority', 'Medium Priority', 'High Priority']
))

# Confusion matrix
cm = confusion_matrix(y_test, y_test_pred)
print("="*60)
print("CONFUSION MATRIX")
print("="*60)
print(cm)
print(f"\nCorrect predictions: {np.trace(cm)} out of {cm.sum()}")

# Feature importance
feature_importances = pd.DataFrame({
    'feature': features.columns,
    'importance': rf_classifier.feature_importances_
}).sort_values('importance', ascending=False)

print("\n" + "="*60)
print("TOP 10 FEATURE IMPORTANCES")
print("="*60)
for idx, row in feature_importances.head(10).iterrows():
    print(f"  {row['feature']:<30s} {row['importance']:.4f}")

# Save metrics to file
print("\n" + "="*60)
print("SAVING RESULTS")
print("="*60)

metrics_output = f"""PREDICTIVE ANALYTICS MODEL - PERFORMANCE METRICS
{'='*60}

Model: Random Forest Classifier
Dataset: Breast Cancer Wisconsin (adapted for priority prediction)
Total Samples: {len(df)}
Training Samples: {len(X_train)}
Testing Samples: {len(X_test)}

{'='*60}
TEST SET PERFORMANCE
{'='*60}

Accuracy:  {test_accuracy:.4f} ({test_accuracy*100:.2f}%)
Precision: {test_precision:.4f}
Recall:    {test_recall:.4f}
F1-Score:  {test_f1:.4f}

{'='*60}
CROSS-VALIDATION RESULTS
{'='*60}

Mean CV Score: {cv_scores.mean():.4f}
Std Deviation: {cv_scores.std():.4f}

{'='*60}
CLASSIFICATION REPORT
{'='*60}

{classification_report(y_test, y_test_pred, target_names=['Low Priority', 'Medium Priority', 'High Priority'])}

{'='*60}
CONFUSION MATRIX
{'='*60}

{cm}

Correct predictions: {np.trace(cm)} out of {cm.sum()}

{'='*60}
MODEL INTERPRETATION
{'='*60}

The Random Forest model achieved {test_accuracy*100:.2f}% accuracy in predicting
issue priorities. The F1-score of {test_f1:.4f} indicates a good balance between
precision and recall across all priority classes.

This model can be used in software development environments to:
1. Automatically triage incoming issues
2. Allocate resources based on predicted priority
3. Reduce manual prioritization effort
4. Improve response time for high-priority issues

{'='*60}
"""

with open('model_metrics.txt', 'w') as f:
    f.write(metrics_output)

print("[OK] Metrics saved to 'model_metrics.txt'")

print("\n" + "="*60)
print("FINAL SUMMARY")
print("="*60)
print(f"Accuracy:  {test_accuracy*100:.2f}%")
print(f"F1-Score:  {test_f1:.4f}")
print(f"CV Score:  {cv_scores.mean():.4f}")
print("\n[SUCCESS] Model training and evaluation completed!")
print("="*60)
