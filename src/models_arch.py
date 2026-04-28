
# Ce fichier définit les architectures des modèles utilisés dans le projet.
# Il est utilisé par le serveur Flask pour reconstruire les modèles avant de charger les poids sauvegardés.


import os
os.environ["USE_TF"] = "1"
os.environ["TF_KERAS"] = "1"

import tensorflow as tf
from tensorflow.keras import layers, Model
from transformers import TFDistilBertModel

def build_nlp_model():

    """
    Reproduit l'architecture du modele NLP
    Les paramètres doivent rester identiques à ceux utilisés lors de l'entraînement
    pour permettre le chargement correct des poids.
    """
    input_ids = layers.Input(shape=(192,), dtype="int32", name="input_ids")
    attention_mask = layers.Input(shape=(192,), dtype="int32", name="attention_mask")
    
    bert_base = TFDistilBertModel.from_pretrained("distilbert-base-uncased")
    
    
    bert_output = layers.Lambda(
        lambda inputs: bert_base(input_ids=inputs[0], attention_mask=inputs[1]).last_hidden_state
    )([input_ids, attention_mask])
    
    cls_token_output = bert_output[:, 0, :]
    h = layers.Dropout(0.1)(cls_token_output)
    out = layers.Dense(1, activation="sigmoid", name="output_layer")(h)
    
    return Model(inputs=[input_ids, attention_mask], outputs=out)



def build_cnn_model():
    """
    Reproduit exactement l'architecture du CNN utilisée lors de l'entraînement.
    Toute modification de cette architecture (taille d'entrée, nombre de filtres, couches Dense...)
    rendrait le chargement des poids impossible.
    """
    image_size = 256
    inputs = layers.Input(shape=(image_size, image_size, 3))
    
    couche = layers.Conv2D(32, (3,3), activation="relu", name="ConvLayer1", padding='same', kernel_initializer='he_normal')(inputs)
    couche = layers.MaxPooling2D((2,2), name="MaxPooling1")(couche)
    couche = layers.Conv2D(64, (3,3), activation="relu", name="ConvLayer2", padding='same', kernel_initializer='he_normal')(couche)
    couche = layers.MaxPooling2D((2,2), name="MaxPooling2")(couche)
    couche = layers.Conv2D(128, (3,3), activation="relu", name="ConvLayer3", padding='same', kernel_initializer='he_normal')(couche)
    couche = layers.MaxPooling2D((2,2), name="MaxPooling3")(couche)
    couche = layers.Flatten(name="FlattenLayer")(couche)
    couche = layers.Dense(128, activation="relu", name="DenseLayer1")(couche)
    couche = layers.Dropout(0.5)(couche)
    output = layers.Dense(1, activation="sigmoid", name="OutputLayer")(couche)
    
    return Model(inputs=inputs, outputs=output, name="cnn_minimal")