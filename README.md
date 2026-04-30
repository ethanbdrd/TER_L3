# Projet CLIP 

L'objectif de ce projet est de réaliser un modèle nommé "CLIP" qui doit être capable de donner la phrase la plus proche d'une image ou inversement.

## Installation et lancement
Placez-vous à la racine du projet dans votre terminal.
### Installation des dépendances

```bash
pip install -r requirements.txt
```

### Téléchargement des modèles

Veuillez vous rendre sur https://filesender.renater.fr/?s=download&token=0dfa4339-5872-495c-9024-6bb2605d1a7a , télécharger :
- POIDS_CNN_dog_bicycle.weights.h5
- POIDS_NLP_dog_bicycle.weights.h5
- mon_modele_final
Et les placer à la racine du projet.

### Lancement d'un **serveur flask local**.
```bash
flask --app flaskServer.py run
``` 
Accédez ensuite à l'interface via : `http://127.0.0.1:5000`


## Technologies utilisées

- **Flask** : Architecture serveur et gestion des routes.
- **PILLOW** : Traitement des images 
- **TensorFlow** : Charger notre modèle pré-entrainé sur Google collab
- **NumPy** : Transformer et formater l'image en une matrice exploitable par notre modèle

## GitFlow

#### Deux branches principales :
- `main` : Version stable
- `develop` : Version en cours de développement

Lorsque vous souhaitez développer une feature de votre côté :
```bash
git checkout develop
git checkout -b feature/<votrefeature>
```    
Une fois terminé :
```bash
git add <vosFichiersModifiés>
git commit -m "<Message de commit>"
git push -u origin feature/<votrefeature>
```


## Architecture du projet

!["Schéma présentant l'architcture du projet"](./images/architectureProjet.png)

## Architecture du serveur

!["Schéma présentant l'architecture du serveur"](./images/serverUML.png)
