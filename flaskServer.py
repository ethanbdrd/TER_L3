# Importation des modules nécessaire au bon fonctionnement du serveur
from flask import Flask,request,render_template,redirect, url_for

# Importation de la librairie Pillow pour le traitement d'image
from PIL import Image

#Importation de la librarie tensorflow pour utilisation du modele
import tensorflow as tf

from src.requestObject import requestObject
from transformers import AutoTokenizer
import numpy as np
app = Flask(__name__)
chargement_modele = tf.keras.models.load_model('elephantModel.h5') #Chargement du modèle


model_clip_image = tf.keras.models.load_model('CNN_dog_bicycle.h5')
modele_text=tf.keras.models.load_model('NLP_dog_bicycle.h5')
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
# On crée l'encodeur qui s'arrête à la couche Dense
image_encoder = tf.keras.Model(
    inputs=model_clip_image.input, 
    outputs=model_clip_image.get_layer("DenseLayer1").output
)

# Page d'envoi d'une image ou d'une donnée textuelle.
@app.route("/")
def index():
    return render_template('index.html')

#Si l'utilisateur essaye d'aller sur /predict sans soumettre le formulaire, il sera redirigé
@app.route("/predict", methods=["GET"])
def redirection():
    return redirect(url_for('index'))



# Route gérant les données envoyée par l'utilisateur.
@app.route("/predict", methods=["POST"])
def traitement():

    text = request.form
    file = request.files

    if file.get("file"):

        print("Récupération de l'image...")
        fichier = request.files['file']
        image = Image.open(fichier.stream)
        
        print("Propriétés de l'image")
        print(f"Format : {image.format}, Taille : {image.size}")

        instanceModel = requestObject("file",model_clip_image,text=None,file=image)
        resultat,score=instanceModel.doPredictionOnFile()

        image.close()

        
        return render_template('index.html',prediction=resultat,probability=score)

    elif text.get("text"):

        print("Récupération du texte...")
        userTexte = text["text"]

        print(f"Texte reçu de la part d'un client : {userTexte}")
        instanceModel = requestObject("text", modele_text, tokenizer=tokenizer, text=userTexte)
        resultat, score = instanceModel.doPredictionOnText()
        
        return render_template('index.html', prediction=resultat, probability=score)

    
    #Ce cas est déjà traité car on ne laisse pas la possibilité de soumettre si il y a aucune donnée, mais on préfère laisser on sait jamais
    else:
        print("Tentative d'envoie sans aucune données.")
        return "Erreur : Aucune donnée fournie", 400
    
if __name__ == '__main__':
     app.run(debug=True)