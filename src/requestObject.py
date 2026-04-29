# Cette classe fait le lien entre le serveur Flask et les modèles de prédiction.
# Elle gère deux types d'entrées : image (file) et texte (text),
# et expose des méthodes de prédiction adaptées à chaque modèle.

import numpy as np

class requestObject:
    def __init__(self, inputType, model, tokenizer=None, text=None, file=None):
        if inputType != "text" and inputType != "file":
            raise ValueError(f"L'inputType '{inputType}' n'est pas supporté (attendu: 'text' ou 'file').")
        self.max_len = 192
        self.inputType = inputType
        self.model = model  # Référence au modèle déjà chargé par le serveur
        self.tokenizer = tokenizer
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

        # Redimensionnement à 256x256, format utilisé lors de l'entraînement du CNN
        img = self.file.resize((256, 256))
        img_tableau = np.array(img)
        img_tableau = np.expand_dims(img_tableau, axis=0)
        img_tableau = img_tableau / 255.0

        prediction = self.model.predict(img_tableau)
        score = float(prediction[0][0])

        # score < 0.5 → classe 0 → Chien / score > 0.5 → classe 1 → Vélo
        resultat = "C'est un Chien" if score < 0.5 else "C'est un Vélo"
        confiance = (1 - score) * 100 if score < 0.5 else score * 100
        return resultat, round(confiance, 2)

    def doPredictionOnText(self):
        if self.text is None:
            return "Erreur : pas de texte", 0.0

        enc = self.tokenizer(
            [self.text],
            truncation=True,
            padding="max_length",
            max_length=self.max_len,
            return_tensors="tf"
        )
        prediction = self.model.predict({
            "input_ids": enc["input_ids"],
            "attention_mask": enc["attention_mask"]
        })
        score = float(prediction[0][0])

        # Confiance basée sur la distance à l'extrémité (sortie sigmoid binaire)
        if score > 0.5:
            resultat = "C'est un Vélo"
            confiance = score * 100
        else:
            resultat = "C'est un Chien"
            confiance = (1 - score) * 100

        return resultat, round(confiance, 2)