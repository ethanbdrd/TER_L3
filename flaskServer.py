# Importation des modules nécessaire au bon fonctionnement du serveur
from flask import Flask,request,render_template,redirect, url_for

# Importation de la librairie Pillow pour le traitement d'image
from PIL import Image

#Importation de la librarie tensorflow pour utilisation du modele
import tensorflow as tf

from src.requestObject import requestObject

app = Flask(__name__)
chargement_modele = tf.keras.models.load_model('elephantModel.h5') #Chargement du modèle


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

        instanceModel = requestObject("file",chargement_modele,text=None,file=image)
        resultat,score=instanceModel.doPredictionOnFile()

        image.close()

        #Si le modèle tend vers 0, c'est un éléphant, donc confiance élevée
        pourcentage_score = round((1-score)*100,2)
        return render_template('index.html',prediction=resultat,probability=pourcentage_score)

    elif text.get("text"):

        print("Récupération du texte...")
        userTexte = text["text"]

        print(f"Texte reçu de la part d'un client : {userTexte}")

        message_retour = "Traitement du texte réussi (Fonctionnalité à venir)"
        return render_template('index.html', prediction=message_retour, probability=1.0)

    
    #Ce cas est déjà traité car on ne laisse pas la possibilité de soumettre si il y a aucune donnée, mais on préfère laisser on sait jamais
    else:
        print("Tentative d'envoie sans aucune données.")
        return "Erreur : Aucune donnée fournie", 400
    
if __name__ == '__main__':
     app.run(debug=True)