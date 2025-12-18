# README : Projet CLIP 

- L'objectif de ce projet est de réaliser un modèle nommé "CLIP" qui doit être capable de donner la phrase la plus proche d'une image ou l'inverse.

## GitFlow

- Deux branches principales main et devlop ; 

- Lorsque vous souhaitez développer une feature de votre côté :
```bash
git checkout develop
```    
```bash
git branch feature/votrefeature
```
```bash
git checkout feature/votrefeature
```
```bash
git push -u origin feature/votrefeature
```

## Technologies utilisées

- Flask ( architecture serveur )
```bash
pip install Flask
```
```python
# Lancement d'un serveur flask local.
flask --app flaskServer.py run
``` 

- Blibliothèque Keras
```bash
pip install --upgrade keras
```
```python
import keras
```

## Architecure du projet

!["Schéma présentant l'architcture du projet"](./images/architectureProjet.png)

## Architecture du serveur

!["Schéma présentant l'architecture du serveur"](./images/serverUML.png)
