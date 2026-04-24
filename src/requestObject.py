#import de bibliothèque pour transformation d'images
import numpy as np

"""
Cette classe a pour but de faire le lien entre le serveur et le modèle.
Quand le serveur a besoin du modèle, il instancie cette classe en donnant le type de l'input, le modele et son contenu
Pour l'instant un seul modèle est disponible, la reconnaissance d'éléphants
L'objet a à disposition des méthodes dont DoPredictionOnFile, qui va renvoyer un score et une prédiction en fonction de l'image fournie
"""

class requestObject:

    def __init__(self,inputType,model,tokenizer=None,text=None,file=None):
        
        if inputType != "text" and inputType != "file":
            raise ValueError(f"L'inputType '{inputType}' n'est pas supporté (attendu: 'text' ou 'file').")

        self.inputType = inputType
        self.model = model # On stocke la référence au modèle déjà chargé par le serveur
        self.tokenizer=tokenizer
        if inputType == "text":
            self.text = text
            self.file = None
        else:
            self.file = file
            self.text = None

    def getRequestType(self):
        return self.inputType
    
    def getRessourceGivenByTheUser(self):
        if self.getRequestType() == "text":
            return self.text
        else:
            return self.file
    
    def doPredictionOnFile(self):
        if self.file is None:
            return "Erreur : Pas de fichier", 0.0
        
        img = self.file.resize((128,128))   #Formatage de l'image en 128x128, format utilisé pour entrainé le modèle

        #Traduction de l'image en tableau exploitable par le modèle
        img_tableau = np.array(img)
        img_tableau = np.expand_dims(img_tableau,axis=0)
        img_tableau = img_tableau/255.0

        #Le modèle fait sa prédiction
        prediction = self.model.predict(img_tableau)
        score = float(prediction[0][0])

        #Si score < 0.5, c'est que c'est la classe 0 donc un Éléphant
        resultat = "C'est un élephant" if score<0.5 else "C'est pas un éléphant"

        return resultat, score
    

    def doPredictionOnText(self):
        if self.text is None:
            return "Erreur : pas de texte", 0.0
            
        enc = self.tokenizer([self.text], truncation=True, padding="max_length", max_length=self.max_len, return_tensors="tf")
        
        
        prediction = self.model.predict({
            "input_ids": enc["input_ids"], 
            "attention_mask": enc["attention_mask"]
        })
        
        score = float(prediction[0][0])
        
        # Confiance spécifique à la Sigmoid : distance à l'extrémité (0 ou 1) car le score est une probabilité binaire.
        if score > 0.5:
            resultat = "C'est un Vélo"
            confiance = score * 100
        else:
            resultat = "C'est un Chien"
            confiance = (1 - score) * 100
            
        return resultat, round(confiance, 2)