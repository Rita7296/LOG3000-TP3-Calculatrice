# LOG3000 – TP3

## Calculatrice Web avec Flask

---

## 1. Présentation du projet

Ce projet a été réalisé dans le cadre du cours LOG3000.  
Il consiste à structurer, documenter, tester et améliorer une application web de calculatrice développée avec le framework Flask en Python.

La base de code initiale fournie était partiellement documentée et contenait certaines anomalies dans l’implémentation des opérations mathématiques.  
Le travail réalisé vise à :

- Structurer le dépôt GitHub selon des pratiques professionnelles
- Documenter chaque module et chaque fonction
- Ajouter une suite de tests unitaires
- Identifier et corriger les bogues
- Mettre en place un flux de contribution basé sur Git (issues, branches, pull requests)

L’objectif final est de livrer une application fiable, documentée et validée par des tests unitaires, conformément aux bonnes pratiques de développement logiciel.

---

## 2. Équipe

Équipe 38

- Rita Jaafri Hayani
- Nawal Benesrighe
- Hossam Moustafa

---

## 3. Architecture du projet

```
LOG3000-TP3-Calculatrice/
│
├── app.py              # Application Flask principale
├── operators.py        # Implémentation des opérations mathématiques
│
├── templates/          # Interface utilisateur (HTML)
│   └── index.html
│
├── static/             # Feuilles de style (CSS)
│   └── style.css
│
├── tests/              # Tests unitaires
│
└── README.md           # Documentation principale
```

---

## 4. Prérequis

Les éléments suivants doivent être installés sur la machine :

- Python 3.10 ou version supérieure
- pip
- Git

---

## 5. Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/Rita7296/LOG3000-TP3-Calculatrice.git
cd LOG3000-TP3-Calculatrice

```

### 2. (Recommandé) Créer un environnement virtuel

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install flask pytest
```

---

## 6. Exécution de l’application

Lancer le serveur :

```bash
python app.py
```

L’application sera accessible à l’adresse :

```bash
http://127.0.0.1:5000
```

---

## 7. Utilisation

- Saisir une expression mathématique simple (exemple : 5+3)
- Cliquer sur "="
- Le résultat s’affiche dans le champ principal
- Limitations actuelles :
  - Une seule opération par expression
  - Deux opérandes uniquement
  - Opérateurs supportés : +, -, \*, /
  - Pas de gestion d’expressions complexes

---

## 8. Tests

Les tests unitaires sont situés dans le dossier tests/.

Pour exécuter les tests :

```bash
pytest
```

Les tests permettent de :

- Vérifier le bon fonctionnement des opérations
- Identifier les anomalies
- Valider les corrections apportées

---

## 9. Flux de contribution

Le projet suit un workflow Git structuré :

- Création d’une issue pour chaque bogue identifié
- Création d’une branche dédiée à l’issue
- Implémentation de la correction sur la branche
- Commit avec message clair
- Création d’une Pull Request
- Revue et fusion après validation des tests
- Aucune modification directe n’est effectuée sur la branche principale sans validation préalable

---

## 10. Objectif pédagogique

Ce projet permet d’appliquer :

- Les bonnes pratiques de gestion de versions
- La documentation professionnelle de code
- L’écriture de tests unitaires
- La gestion des bogues via GitHub
- La structuration d’un projet logiciel complet

---

## 11. Rapport final

Le rapport final de ce projet (3 pages) a été rédigé conformément aux exigences du TP3.
Il documente :

- La mise en place du dépôt et la structure du projet
- La documentation de la base de code
- L'identification et la correction des bogues
- Le workflow Git utilisé (issues, branches, pull requests)
- Les leçons apprises et les bonnes pratiques appliquées

**Note** : Le rapport final est remis séparément sur la plateforme de cours (StudiUM/Moodle).
