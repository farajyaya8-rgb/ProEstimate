
# ProEstimate

### Logiciel de gestion des estimations de poids et de coûts

ProEstimate est une application web développée avec Python et Flask. Elle permet de gérer des estimations, de calculer automatiquement les poids et les coûts, et de conserver un historique des opérations.

## Fonctionnalités

- Tableau de bord avec aperçu des estimations.
- Création de nouvelles estimations.
- Calcul automatique du poids total.
- Calcul automatique du coût total.
- Consultation de l'historique.
- Modification des estimations enregistrées.
- Suppression individuelle des estimations.
- Suppression complète de l'historique.
- Stockage des données avec SQLite.

## Technologies utilisées

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Structure du projet

```text
ProEstimate/
│
├── main.py
├── calculs.py
├── database.py
├── gestion.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   ├── nouvelle_estimation.html
│   ├── historique.html
│   └── modifier_estimation.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

## Installation

### 1. Cloner le projet

```bash
git clone https://github.com/farajyaya8-rgb/ProEstimate.git
```

### 2. Accéder au dossier

```bash
cd ProEstimate
```

### 3. Installer les dépendances

```bash
py -m pip install -r requirements.txt
```

### 4. Lancer l'application

```bash
py main.py
```

### 5. Ouvrir dans le navigateur

```text
http://127.0.0.1:5000/
```

## Base de données

ProEstimate utilise SQLite pour enregistrer les estimations.

La base de données locale est créée automatiquement au démarrage de l'application.

## Auteur

**Développé dans le cadre d'un projet personnel d'apprentissage et de développement logiciel.**

## Licence

Projet personnel.
