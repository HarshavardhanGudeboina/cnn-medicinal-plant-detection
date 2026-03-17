import os
import tensorflow as tf
import numpy as np
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from keras.utils import load_img, img_to_array

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Load trained CNN model
model = tf.keras.models.load_model("model.h5", compile=False)
print("Model Loaded Successfully")

# Plant classes
plant_classes = [
"Rasna Leaf",
"Arive-Dantu Leaf",
"Jackfruit Leaf",
"Neem Leaf",
"Basale Leaf",
"Indian Mustard Leaf",
"Karanda Leaf",
"Lemon Leaf",
"Roxburgh fig Leaf",
"Peepal Tree Leaf",
"Hibiscus Leaf",
"Jasmine Leaf",
"Mango Leaf",
"Mint Leaf",
"Drumstick Leaf",
"Curry Leaf",
"Tulsi Leaf",
"Betel Leaf",
"Guava Leaf",
"Pomegranate Leaf"
]

# Prediction function
def predict_leaf(img_path):

    img = load_img(img_path, target_size=(224,224))
    img = img_to_array(img)

    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)

    class_index = np.argmax(prediction)

    return plant_classes[class_index]


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]

    if file.filename == "":
        return "No selected file"

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(filepath)

    result = predict_leaf(filepath)

    return result


if __name__ == "__main__":
    app.run(debug=True)