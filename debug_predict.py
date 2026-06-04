import os
from src.train import train_pipeline
from src.predict import predict_image

root = os.getcwd()
print('cwd', root)
print('dataset dirs:', os.listdir('static/dataset'))
print('apple count', len([f for f in os.listdir('static/dataset/apple') if f.lower().endswith('.png') or f.lower().endswith('.jpg')]))
print('mango count', len([f for f in os.listdir('static/dataset/mango') if f.lower().endswith('.png') or f.lower().endswith('.jpg')]))
metrics = train_pipeline()
print('metrics', metrics)
print('apple sample ->', predict_image('static/dataset/apple/apple_0.png'))
print('mango sample ->', predict_image('static/dataset/mango/mango_0.png'))
