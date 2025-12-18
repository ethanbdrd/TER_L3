# Projet CLIP 

- L'objectif de ce projet est de réaliser un modèle nommé **"CLIP"** qui doit être capable de donner la phrase la plus proche d'une image ou l'inverse.

- Aujourd'hui le projet est dans une phase de **prototypage**. Le modèle actuel n'est pas CLIP mais un modèle capable de reconnaître
s'il y a un éléphant ou non dans l'image envoyée par l'utilisateur. **La fonctionnalité d'envoie de texte n'est pas implémentée.**

---

# GitFlow

- Deux branches principales **main** et **devlop** ; 

- Lorsque vous souhaitez développer une feature de votre côté :
```bash
git checkout devlop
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

---

# Technologies utilisées

- **Flask** ( architecture serveur )
```bash
pip install Flask
```
```python
# Lancement d'un serveur flask local.
flask --app flaskServer.py run
``` 

- Blibliothèque **PILLOW** ( traitement des images )
```python
from PIL import Image
```

- Bibliothèque **TenserFlow** : Charger notre modèle pré-entrainé sur google collab
```bash
pip install tensorflow
```
```python
import tensorflow
```

- Bibliothèque **NumPy** : Transformer et formater l'image en un tableau exploitable
```bash
pip install numpy
```
```python
import numpy
```

---

# Architecure du projet

!["Schéma présentant l'architecture du projet"](./images/architectureProjet.png)

---

# Architecture du serveur (Diagramme UML)

!["Schéma présentant l'architecture du serveur"](./images/serverUML.png)
