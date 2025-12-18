# README : Projet CLIP 

- L'objectif de ce projet est de réaliser un modèle nommé "CLIP" qui doit être capable de donner la phrase la plus proche d'une image ou l'inverse.

## GitFlow

- Deux branches principales main et devlop ; 

- Lorsque vous souhaitez développer une feature de votre côté :
    - git checkout devlop
    - git branch feature/votrefeature
    - git checkout feature/votrefeature
    - git push -u origin feature/votrefeature

## Technologies utilisées

- Python
    - Flask ( architecture serveur )
	- pip install Flask
	- flask --app ./src/flaskServer.py run ( Ouvre un serveur de test local )

## Architecure du projet

!["Schéma présentant l'architcture du projet"](./images/architectureProjet.png)
