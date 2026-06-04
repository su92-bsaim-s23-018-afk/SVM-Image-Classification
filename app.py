import os
import secrets
from flask import Flask, render_template, request, redirect, flash
from werkzeug.utils import secure_filename
from src.predict import predict_image

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
DATASET_FOLDER = os.path.join(BASE_DIR, 'static', 'dataset')
MODEL_FOLDER = os.path.join(BASE_DIR, 'static', 'models')
RESULTS_FOLDER = os.path.join(BASE_DIR, 'static', 'results')

for folder in [UPLOAD_FOLDER, DATASET_FOLDER, MODEL_FOLDER, RESULTS_FOLDER]:
    os.makedirs(folder, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/results')
def results():
    acc = request.args.get('acc', 'N/A')
    return render_template('results.html', accuracy=acc)

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                prediction = predict_image(filepath)
                return render_template('predict.html', prediction=prediction, image_path=filepath)
            except Exception as e:
                flash(f'Prediction error: {str(e)}', 'danger')
                return redirect(request.url)
                
    return render_template('predict.html', prediction=None)

if __name__ == '__main__':
    app.run(debug=True)
