# Module Tests

## Rôle du module

Ce module contient les tests unitaires permettant de valider
le bon fonctionnement des opérations mathématiques et de la route Flask.

## Prérequis et dépendances

Avant d'exécuter les tests, les dépendances suivantes doivent être installées :

- **Flask** : nécessaire pour `test_flask_route.py` qui teste la route principale
- **Pytest** : framework de test utilisé pour exécuter la suite de tests

### Installation des dépendances

À la racine du projet :

```bash
pip install flask pytest
```

Ou, si un fichier `requirements.txt` est disponible :

```bash
pip install -r requirements.txt
```

## Exécution des tests

Depuis la racine du projet :

```bash
pytest
```

Pour exécuter avec plus de détails :

```bash
pytest -v
```

## Couverture des tests

### test_operators.py

Teste les fonctions du module `operators.py` :
- Addition (`add`)
- Soustraction (`subtract`)
- Multiplication (`multiply`)
- Division (`divide`) incluant la division par zéro

### test_flask_route.py

Teste la route principale de l'application Flask :
- Requête GET (affichage de l'interface)
- Requête POST avec expressions valides
- Gestion des erreurs (expressions invalides)

Les échecs de tests permettent d'identifier les bogues présents dans l'implémentation actuelle.

---

## Structure des fichiers

| Fichier | Description |
|---------|-------------|
| `test_operators.py` | Tests des opérations mathématiques |
| `test_flask_route.py` | Tests de la route Flask principale |
