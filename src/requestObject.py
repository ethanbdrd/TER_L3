import warnings
import keras

# GLOBALS
IMAGE_SIZE = 180

class requestObject:

    def __init__(self,inputType,model,text=None,file=None):
        
        if inputType != "text" and inputType != "file":
            warnings.warn("L'inputType n'est pas text ou file abbandon de la requête",UserWarning)

        self.inputType = inputType
        self.model = model

        if inputType == "text":
            self.text = text
        else:
            self.file = file

        return self
    
    def getRequestType(self):
        return self.inputType
    
    def getRessourceGivenByTheUser(self):
        if self.getRequestType() == "text":
            return self.text
        else:
            return self.file
        
    def getPrediction(self):
        
        if self.getRequestType == "file":

            img = keras.utils.load_img(self.getRessourceGivenByTheUser, target_size=IMAGE_SIZE)
            img_array = keras.utils.img_to_array(img)
            img_array = keras.ops.expand_dims(img_array, 0) # Create batch axis

            predictions = self.model.predict(img_array)
            score = float(keras.ops.sigmoid(predictions[0][0]))

            return score