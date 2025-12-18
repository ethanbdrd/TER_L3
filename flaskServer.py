# Importation des modules nécessaire au bon fonctionnement du serveur
from flask import Flask,request,render_template

# Importation de la librairie Pillow pour le traitement d'image
from PIL import Image
from src.requestObject import requestObject

app = Flask(__name__)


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

        instanceModel = requestObject("file",text=None,file=image)
        resultat,score=instanceModel.doPredictionOnFile()
        image.close()

        pourcentage_score = round((1-score)*100,2)
        return render_template('index.html',prediction=resultat,probability=pourcentage_score)

    elif text.get("text"):

        print("Récupération du texte...")
        userTexte = text["text"]

        print(f"Texte reçus de la part d'un client : {userTexte}")

        message_retour = "Traitement du texte réussi"

    else:
        print("Tentative d'envoie sans aucune données.")
        return "Erreur : Aucune donnée fournie", 400
    
    return message_retour