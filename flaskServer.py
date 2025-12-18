# Importation des modules nécessaire au bon fonctionnement du serveur
from flask import Flask,request,render_template

# Importation de la librairie Pillow pour le traitement d'image
from PIL import Image

import tensorflow as tf
import numpy as np
import io

app = Flask(__name__)
model = tf.keras.models.load_model('elephantModel.h5')

# Page d'envoie d'une image ou d'une donnée textuelle.
@app.route("/")
def index():
    return render_template('index.html')

# Route gérant les données envoyée par l'utilisateur.
@app.route("/predict", methods=["POST"])
def traitement():

    text = request.form
    file = request.files
    message_retour = "" 

    if file.get("file"):

        print("Récupération de l'image...")
        fichier = request.files['file']
        image = Image.open(fichier.stream)

        print("Propriétés de l'image")
        print(f"Format : {image.format}, Taille : {image.size}")

        fichier.seek(0)
        img = Image.open(io.BytesIO(fichier.read()))
        img = img.resize((128,128))

        img_tableau = np.array(img)
        img_tableau = np.expand_dims(img_tableau,axis=0)
        img_tableau = img_tableau/255.0

        prediction = model.predict(img_tableau)
        score = float(prediction[0][0])

        resultat = "C'est un élephant" if score>0.5 else "C'est pas un éléphant"

        message_retour = f"{resultat} avec un score de {score}"

    elif text.get("text"):

        print("Récupération du texte...")
        userTexte = text["text"]

        print(f"Texte reçus de la part d'un client : {userTexte}")

        message_retour = "Traitement du texte réussi"

    else:
        print("Tentative d'envoie sans aucune données.")
        return "Erreur : Aucune donnée fournie", 400
    
    return message_retour