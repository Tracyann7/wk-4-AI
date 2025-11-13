# Task 3: Predictive Analytics for Resource Allocation

## Overview
This task demonstrates machine learning for predicting issue priority levels using a Random Forest classifier. The model helps automate resource allocation in software development by predicting whether issues should be classified as high, medium, or low priority.

## Files
- `predictive_model.ipynb` - Complete Jupyter notebook with model training and evaluation
- `model_metrics.txt` - Performance metrics output (generated after running notebook)
- `dataset/` - Directory for storing dataset (uses sklearn's built-in Breast Cancer dataset)
- `README.md` - This file

## Dataset
**Breast Cancer Wisconsin Dataset**
- Source: Scikit-learn built-in datasets
- Samples: 569
- Features: 30 numerical features
- Adaptation: We create 3 priority classes (high/medium/low) from the binary classification to simulate software issue prioritization

## Model Details
- **Algorithm:** Random Forest Classifier
- **Training/Test Split:** 80% / 20%
- **Cross-Validation:** 5-fold
- **Evaluation Metrics:**
  - Accuracy
  - Precision
  - Recall
  - F1-Score
  - Confusion Matrix

## Running the Notebook

### Prerequisites
```bash
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

### Launch Jupyter Notebook
```bash
cd part2_practical/task3_predictive_analytics
jupyter notebook predictive_model.ipynb
```

### Execute All Cells
1. Click "Kernel" → "Restart & Run All"
2. Wait for all cells to execute (~1-2 minutes)
3. Review outputs, visualizations, and metrics

## Expected Results
- **Accuracy:** ~85-95%
- **F1-Score:** ~0.85-0.95
- **Visualizations:**
  - Priority distribution bar chart
  - Feature correlation heatmap
  - Confusion matrix heatmap
  - Feature importance bar chart

## Model Interpretation

The trained model predicts issue priority based on multiple features. In a real-world scenario, these features would represent:
- Code complexity metrics
- Number of affected users
- Historical resolution time
- Issue severity indicators
- Component criticality

## Real-World Applications
1. **Automated Issue Triage:** Instantly prioritize incoming bug reports
2. **Resource Allocation:** Direct developer attention to high-priority items
3. **Sprint Planning:** Predict effort and priority for backlog items
4. **SLA Management:** Ensure critical issues receive timely attention

## Performance Metrics Location
After running the notebook, detailed metrics are saved to:
- `model_metrics.txt` - Text file with complete performance report

## Notes for Presentation
When creating your 3-minute video demo:
1. Show the notebook structure and key cells
2. Demonstrate running the training process
3. Highlight the accuracy and F1-score results
4. Explain the confusion matrix visualization
5. Discuss feature importance findings
6. Connect results to real-world software engineering applications
