import warnings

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
        return self.getRequestType()