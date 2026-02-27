"""
Module de tests unitaires pour les opérations mathématiques
et la fonction calculate de l'application Flask.

Ces tests permettent de vérifier le bon fonctionnement
des fonctions définies dans operators.py et app.py.
"""
import sys
import os

# Ajout du dossier parent au chemin Python afin de permettre
# l'import des modules situés à la racine du projet
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from operators import add, subtract, multiply, divide
from app import calculate, OPS


# =============================================
#  Tests unitaires – Module operators.py
# =============================================

# ---------- Addition ----------

def test_add_positive():
    """Vérifie l'addition de deux nombres positifs."""
    assert add(2, 3) == 5


def test_add_zero():
    """Vérifie l'addition avec zéro."""
    assert add(0, 5) == 5
    assert add(5, 0) == 5


def test_add_negative():
    """Vérifie l'addition avec des nombres négatifs."""
    assert add(-2, -3) == -5
    assert add(-2, 3) == 1


def test_add_floats():
    """Vérifie l'addition de nombres décimaux."""
    assert add(1.5, 2.5) == 4.0


# ---------- Soustraction ----------

def test_subtract_positive():
    """Vérifie que subtract(5, 3) retourne 2 (a - b)."""
    assert subtract(5, 3) == 2


def test_subtract_result_negative():
    """Vérifie la soustraction donnant un résultat négatif."""
    assert subtract(3, 5) == -2


def test_subtract_zero():
    """Vérifie la soustraction avec zéro."""
    assert subtract(5, 0) == 5
    assert subtract(0, 5) == -5


def test_subtract_same():
    """Vérifie que soustraire un nombre de lui-même donne 0."""
    assert subtract(7, 7) == 0


def test_subtract_negative():
    """Vérifie la soustraction de nombres négatifs."""
    assert subtract(-3, -5) == 2


# ---------- Multiplication ----------

def test_multiply_positive():
    """Vérifie la multiplication de deux entiers positifs."""
    assert multiply(4, 3) == 12


def test_multiply_by_zero():
    """Vérifie que la multiplication par zéro retourne 0."""
    assert multiply(5, 0) == 0
    assert multiply(0, 5) == 0


def test_multiply_by_one():
    """Vérifie que la multiplication par 1 retourne le même nombre."""
    assert multiply(7, 1) == 7


def test_multiply_negative():
    """Vérifie la multiplication avec des nombres négatifs."""
    assert multiply(-2, 3) == -6
    assert multiply(-2, -3) == 6


def test_multiply_floats():
    """Vérifie la multiplication de nombres décimaux."""
    assert multiply(2.5, 4) == 10.0


# ---------- Division ----------

def test_divide_exact():
    """Vérifie la division exacte."""
    assert divide(8, 2) == 4


def test_divide_decimal():
    """Vérifie que la division retourne un résultat décimal."""
    assert divide(5, 2) == 2.5


def test_divide_by_one():
    """Vérifie que diviser par 1 retourne le même nombre."""
    assert divide(9, 1) == 9


def test_divide_negative():
    """Vérifie la division avec des nombres négatifs."""
    assert divide(-10, 2) == -5
    assert divide(10, -2) == -5


def test_divide_by_zero():
    """Vérifie que la division par zéro lève une exception."""
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


# =============================================
#  Tests unitaires – Fonction calculate (app.py)
# =============================================

def test_calculate_addition():
    """Vérifie le calcul d'une addition via calculate."""
    assert calculate("2+3") == 5


def test_calculate_subtraction():
    """Vérifie le calcul d'une soustraction via calculate."""
    assert calculate("10-4") == 6


def test_calculate_multiplication():
    """Vérifie le calcul d'une multiplication via calculate."""
    assert calculate("3*7") == 21


def test_calculate_division():
    """Vérifie le calcul d'une division via calculate."""
    assert calculate("9/3") == 3


def test_calculate_with_spaces():
    """Vérifie que les espaces dans l'expression sont gérés."""
    assert calculate("  5 + 3  ") == 8


def test_calculate_decimal_result():
    """Vérifie un résultat décimal via calculate."""
    assert calculate("7/2") == 3.5


def test_calculate_empty_expression():
    """Vérifie qu'une expression vide lève ValueError."""
    with pytest.raises(ValueError):
        calculate("")


def test_calculate_none_expression():
    """Vérifie qu'une expression None lève ValueError."""
    with pytest.raises(ValueError):
        calculate(None)


def test_calculate_no_operator():
    """Vérifie qu'une expression sans opérateur lève ValueError."""
    with pytest.raises(ValueError):
        calculate("42")


def test_calculate_multiple_operators():
    """Vérifie qu'une expression avec plusieurs opérateurs lève ValueError."""
    with pytest.raises(ValueError):
        calculate("2+3+4")


def test_calculate_invalid_operands():
    """Vérifie que des opérandes non numériques lèvent ValueError."""
    with pytest.raises(ValueError):
        calculate("abc+def")


def test_calculate_operator_at_start():
    """Vérifie qu'un opérateur en début d'expression lève ValueError."""
    with pytest.raises(ValueError):
        calculate("+5")


def test_calculate_operator_at_end():
    """Vérifie qu'un opérateur en fin d'expression lève ValueError."""
    with pytest.raises(ValueError):
        calculate("5+")


def test_calculate_whitespace_advanced():
    """Vérifie que les tabs et retours à la ligne sont gérés."""
    assert calculate("\t2+\n3") == 5
    assert calculate("2    +    3") == 5


def test_calculate_decimal_approx():
    """Vérifie la précision des nombres décimaux."""
    assert calculate("0.1+0.2") == pytest.approx(0.3)
    assert calculate("1.5*2.5") == 3.75


def test_calculate_invalid_type():
    """Vérifie qu'un type non-string lève ValueError."""
    with pytest.raises(ValueError):
        calculate(123)


# =============================================
#  Test du mapping des opérateurs (OPS)
# =============================================

def test_operator_mapping():
    """Vérifie que le dictionnaire OPS est correctement défini."""
    assert OPS['+'] is add
    assert OPS['-'] is subtract
    assert OPS['*'] is multiply
    assert OPS['/'] is divide
    assert len(OPS) == 4
