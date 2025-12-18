import warnings

import tensorflow as tf
import numpy as np

class requestObject:

    def __init__(self,inputType,text=None,file=None):
        
        if inputType != "text" and inputType != "file":
            warnings.warn("L'inputType n'est pas text ou file abbandon de la requête",UserWarning)

        self.inputType = inputType
        self.model = tf.keras.models.load_model('elephantModel.h5')

        if inputType == "text":
            self.text = text
        else:
            self.file = file

    def getRequestType(self):
        return self.inputType
    
    def getRessourceGivenByTheUser(self):
        if self.getRequestType() == "text":
            return self.text
        else:
            return self.file
    
    def doPredictionOnFile(self):
        img = self.file.resize((128,128))
        print(img)

        img_tableau = np.array(img)
        img_tableau = np.expand_dims(img_tableau,axis=0)
        img_tableau = img_tableau/255.0

        prediction = self.model.predict(img_tableau)
        score = float(prediction[0][0])

        resultat = "C'est un élephant" if score<0.5 else "C'est pas un éléphant"

        return resultat, score
        