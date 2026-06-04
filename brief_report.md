# SVM Image Classification Web App: Project Report

## Executive Summary

This project is a Flask-based image classification web app using Support Vector Machines (SVM) and Histogram of Oriented Gradients (HOG). It enables users to upload images, run predictions, and view results from a trained model. The main goal is to demonstrate a complete machine learning pipeline with a simple web interface.

## Project Architecture

- `app.py`: Flask controller for routes, upload handling, and prediction requests.
- `src/preprocessing.py`: Image loading and HOG feature extraction.
- `src/model.py`: SVM model creation.
- `src/train.py`: Training, evaluation, and model saving.
- `src/predict.py`: Predicting class labels from uploaded images.

The app stores datasets in `static/dataset`, uploads in `static/uploads`, models in `static/models`, and results in `static/results`.

## Data Processing

The pipeline resizes all images to 64x64 pixels and extracts HOG features for each image. HOG transforms image content into a fixed-length vector that captures shape and edge information. This feature vector is used to train an SVM classifier.

## Model Training

Training uses a folder-based dataset where each subfolder represents a class. Key steps:
- Load and preprocess images from `static/dataset`
- Extract HOG features
- Split data into training and test sets (80/20)
- Train an SVM model (`rbf` kernel by default)
- Save model and class labels to `static/models`

The pipeline also generates a confusion matrix image for model evaluation.

## Evaluation

The app evaluates model accuracy on a held-out test set using scikit-learn metrics. The confusion matrix helps identify misclassified classes and assess model strengths.

## User Interface

The web interface includes:
- Home page
- Upload and prediction page
- Results display page

Uploaded images are saved securely, and predictions are shown directly on the prediction page. Bootstrap provides a clean, responsive interface.

## Strengths and Limitations

Strengths:
- Modular design and clear separation of concerns
- Lightweight classical ML workflow
- Interactive web-based prediction

Limitations:
- Best suited for smaller datasets with distinct shapes
- SVM and HOG are less powerful than deep learning for complex images
- No web-based model retraining or advanced hyperparameter tuning

## Conclusion

This project successfully combines a classical SVM image classifier with a Flask web app. It is a practical demonstration of data preprocessing, model training, and online prediction, with room for future improvement through enhanced features and model upgrades.
