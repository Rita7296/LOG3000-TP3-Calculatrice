"""
Module de tests unitaires pour les opérations mathématiques.

Ces tests permettent de vérifier le bon fonctionnement
des fonctions définies dans operators.py.
"""
import sys
import os

# Ajout du dossier parent au chemin Python afin de permettre
# l'import des modules situés à la racine du projet (operators.py)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from operators import add, subtract, multiply, divide


def test_add():
    """
    Vérifie que l'addition retourne la somme correcte.
    """
    assert add(2, 3) == 5


def test_subtract():
    """
    Vérifie que la soustraction retourne le résultat attendu.
    """
    assert subtract(5, 3) == 2


def test_multiply():
    """
    Vérifie que la multiplication retourne le produit attendu.
    """
    assert multiply(4, 3) == 12


def test_divide():
    """
    Vérifie que la division retourne le quotient correct.
    """
    assert divide(8, 2) == 4

def test_divide_decimal():
    """
    Vérifie que la division retourne un résultat décimal
    lorsque le quotient n'est pas un entier.
    """
    assert divide(5, 2) == 2.5
