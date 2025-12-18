# Importation des modules nécessaire au bon fonctionnement du serveur
from flask import Flask
from flask import request
from flask import render_template

app = Flask(__name__)

# Page d'envoie d'une image ou d'une donnée textuelle.
@app.route("/")
def index():
    return render_template('index.html')

# Route gérant les données envoyée par l'utilisateur.
@app.route("/predict", methods=["POST"])
def traitement():

    donnees = request.form
    message_retour = ""

    if donnees.get("file-upload"):
        print("Logique avec une image")
        message_retour = "Traitement de l'image réussi"

    elif donnees.get("text-upload"):
        print("Logique avec du texte")
        message_retour = "Traitement du texte réussi"

    else:
        print("Tentative d'envoie sans aucune données.")
        return "Erreur : Aucune donnée fournie", 400
    
    return message_retour
    
