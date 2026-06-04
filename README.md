# SVM Image Classification Web App

A full-stack machine learning web application built with Flask and scikit-learn that uses Support Vector Machines (SVM) and Histogram of Oriented Gradients (HOG) to classify images.

## Features
- Upload and train on any folder-based image dataset.
- Choice of SVM Kernels (RBF, Linear, Poly).
- Real-time image prediction with confidence scores.
- Automatic feature engineering using HOG.
- Frontend UI using Bootstrap 5.

## Installation & Setup

1. **Install dependencies**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Flask Application**
   The model is already trained, so you do not need to retrain it. Simply run:
   ```bash
   python app.py
   ```

3. **Access UI**
   Open your browser and navigate to `http://127.0.0.1:5000/`

4. **Predict an Image**
   Go to the Predict page, upload an image, and see the predicted class.
   ```bash
   python app.py
   ```

4. **Access UI**
   Open your browser and navigate to `http://127.0.0.1:5000/`

## Project Architecture
- `app.py`: Main Flask controller handling routes.
- `src/preprocessing.py`: HOG feature extraction and image transformations.
- `src/model.py`: Model definition and creation logic.
- `src/train.py`: Model training logic, train/test split, and evaluation.
- `src/predict.py`: Image prediction using the saved `Joblib` model.
- `templates/`: HTML structures using Jinja2 and Bootstrap.
- `static/`: Output folder for uploaded files, datasets, models, and results graphs.
