<div align="center">

<h1>CLIP Proto</h1>

<p><strong>A small web app that tells a dog from a bicycle, from a photo or from a sentence.</strong><br>
A first step toward CLIP-style image–text models, built as a university project.</p>

<p>
  <img alt="University project" src="https://img.shields.io/badge/University_project-Université_de_Montpellier-30363D?style=flat-square">
  <img alt="Python" src="https://img.shields.io/badge/Python-30363D?style=flat-square&logo=python&logoColor=white">
  <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-30363D?style=flat-square&logo=tensorflow&logoColor=white">
  <img alt="Hugging Face Transformers" src="https://img.shields.io/badge/Transformers-30363D?style=flat-square&logo=huggingface&logoColor=white">
  <img alt="Flask" src="https://img.shields.io/badge/Flask-30363D?style=flat-square&logo=flask&logoColor=white">
</p>

<img src="images/app-result.png" alt="CLIP Proto interface: an input bar to upload an image or type a description, and a result card showing the predicted class with a confidence score" width="720">

<sub>The web interface: upload an image or type a sentence, then get a prediction with a confidence score (example output).</sub>

</div>

---

## What it is

You give the app either **a picture** or **a short description**, and it answers *"it's a dog"* or *"it's a bicycle"*, with a confidence score.

Behind the interface are two neural networks trained by our team:

- an **image model** (a convolutional neural network, or CNN) that looks at the pixels;
- a **text model** (DistilBERT, a compact language model) that reads the sentence.

Both were trained on the same subject, dogs and bicycles, using pictures and their human-written captions from the public [COCO](https://cocodataset.org/) dataset. That shared ground is the starting point of **CLIP**, the OpenAI approach that learns to connect images and text in a common space so that a photo can be matched to the sentence that describes it, and vice versa. Our prototype builds and serves the two encoders; aligning them in a shared space is the next step.

## University context

This project was carried out in our third year of the **Bachelor's degree in Computer Science** (TER, *supervised research project*) at the **Faculté des Sciences, Université de Montpellier**, between December 2025 and May 2026.

The goal was to go through the whole chain of a machine-learning product as a team: building a dataset, training and evaluating models, then exposing them through a web server with a clean interface, using a Git workflow with feature branches and code reviews.

## Results

Measured on data the models never saw during training:

| Model | Input | Architecture | Test accuracy |
|---|---|---|---|
| Image classifier | 256 × 256 RGB image | 3 convolution blocks + dense layer, trained from scratch | **85.3 %** |
| Text classifier | English sentence | DistilBERT (`distilbert-base-uncased`), fine-tuned | **92.4 %** (ROC-AUC 0.974) |

The text model was evaluated on 3,820 COCO captions (F1-score 0.93 for *dog*, 0.91 for *bicycle*). Training details, curves and confusion matrices are in the notebooks under [`Colabs/`](Colabs/).

## How it works

<p align="center">
  <img src="images/architectureProjet.png" alt="Project architecture: the web browser sends an image or text to the Flask server, which queries the model and returns the answer" width="560">
</p>

1. The browser sends an image or a sentence to a **Flask** server.
2. The server wraps the input in a `requestObject` that prepares it for the right model: resizing and normalising the image, or tokenising the text.
3. The model returns a probability; the server turns it into a label and a confidence score and renders the result page.

<details>
<summary>Server class diagram</summary>
<br>
<p align="center"><img src="images/serverUML.png" alt="UML diagram of the Flask server and the requestObject class" width="640"></p>
</details>

## Run it locally

**Requirements:** Python 3.10 or later and about 2 GB of free disk space (TensorFlow).

```bash
git clone https://github.com/ethanbdrd/TER_L3.git
cd TER_L3
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Model weights.** The trained models are too large for the Git repository and will be published as a [GitHub Release](https://github.com/ethanbdrd/TER_L3/releases). Download the following and place them at the root of the project:

- `POIDS_CNN_dog_bicycle.weights.h5` (image model)
- `POIDS_NLP_dog_bicycle.weights.h5` (text model)
- `mon_modele_final/` (DistilBERT tokenizer and base model)

Then start the server:

```bash
flask --app flaskServer.py run
```

and open <http://127.0.0.1:5000>.

**Try it.** Sample images are in [`static/images_test/`](static/images_test/), including a few deliberately tricky ones (`*_faux.jpg`). Sample sentences are in [`static/phrases_test_nlp_fr.txt`](static/phrases_test_nlp_fr.txt). The text model was trained on English captions, so type your descriptions in English.

## Project structure

```
├── flaskServer.py          Flask server: routes, model loading
├── src/
│   ├── models_arch.py      CNN and DistilBERT architectures (rebuilt before loading weights)
│   └── requestObject.py    Pre-processing and prediction for each input type
├── templates/index.html    Web interface
├── static/
│   ├── style.css
│   ├── ressourcesImages/   Training images (750 dogs, 750 bicycles, from COCO 2017)
│   └── images_test/        Images to try the app with
├── Colabs/                 Training notebooks (Google Colab)
│   ├── NotreCNN.ipynb
│   └── ClassifieurDeTexte.ipynb
└── images/                 Diagrams and screenshots
```

## Limitations

- Only two classes: anything that is neither a dog nor a bicycle will still be classified as one of them.
- The two encoders are trained separately; they do not yet share an embedding space, so the app cannot retrieve the image that best matches a sentence.
- The text model understands English; French input gives less reliable results.

## Team

| | Role |
|---|---|
| **Julian Mirio** | Flask server and routes, `requestObject` class, architecture diagrams, documentation |
| **Ethan Baudrand** | Dataset, image classifier (CNN) and text classifier (DistilBERT) training, web interface, model integration |
| **Matthias Meysonnet** | Model architectures for the server, text-model integration, server fixes |
| **Thanis Dufayard** | Contributions across the project: models, server and interface |

## Credits

- Images and captions: [COCO 2017](https://cocodataset.org/) (Lin et al., *Microsoft COCO: Common Objects in Context*, 2014). Annotations are licensed CC BY 4.0; images remain subject to their original Flickr licences.
- Text encoder: [DistilBERT](https://huggingface.co/distilbert/distilbert-base-uncased) by Hugging Face.
- Inspiration: [CLIP](https://openai.com/index/clip/), Radford et al., *Learning Transferable Visual Models From Natural Language Supervision*, 2021.

<details>
<summary>🇫🇷 En français</summary>

<br>

**CLIP Proto** est une application web qui reconnaît un chien ou un vélo, à partir d'une photo ou d'une phrase, et affiche un indice de confiance. Elle repose sur deux réseaux de neurones entraînés par notre équipe sur le jeu de données public COCO : un CNN pour les images (85,3 % de précision) et un DistilBERT affiné pour le texte (92,4 %).

Il s'agit d'un projet universitaire (TER de L3 Informatique, Faculté des Sciences, Université de Montpellier, 2025-2026). C'est une première étape vers un modèle de type CLIP, capable de relier une image à la phrase qui la décrit.

Réalisé par Julian Mirio, Ethan Baudrand, Matthias Meysonnet et Thanis Dufayard.

</details>
