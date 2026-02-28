"""
Module contenant les opérations mathématiques de base
utilisées par la calculatrice.
"""


def add(a, b):
    """
    Retourne la somme de deux nombres.

    Cette opération est utilisée par la calculatrice pour traiter
    les expressions contenant l'opérateur '+'.

    :param float a: Premier opérande
    :param float b: Deuxième opérande
    :return: Somme de a et b
    :rtype: float
    """
    return a + b


def subtract(a, b):
    """
    Retourne le résultat d'une soustraction.

    L'ordre des opérandes est important : a - b. Cette fonction
    respecte la convention mathématique standard (premier - deuxième).

    :param float a: Premier opérande (minuende)
    :param float b: Deuxième opérande (soustracteur)
    :return: Différence entre a et b
    :rtype: float
    """
    return a - b


def multiply(a, b):
    """
    Retourne le résultat d'une multiplication.

    Utilise l'opérateur '*' de Python pour garantir un résultat
    précis avec les nombres flottants.

    :param float a: Premier facteur
    :param float b: Deuxième facteur
    :return: Produit de a et b
    :rtype: float
    """
    return a * b


def divide(a, b):
    """
    Retourne le résultat d'une division réelle.

    Utilise la division réelle '/' (et non '//' division entière)
    pour garantir un résultat décimal précis. Une exception est
    levée si le dénominateur est zéro.

    :param float a: Numérateur
    :param float b: Dénominateur (ne doit pas être 0)
    :return: Quotient de a par b
    :rtype: float
    :raises ZeroDivisionError: Si b vaut 0
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b
