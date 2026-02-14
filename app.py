"""
Module principal de l'application Flask.
Ce module :
- Initialise l'application Flask
- Définit les routes HTTP
- Analyse et évalue les expressions mathématiques saisies par l'utilisateur
"""

from flask import Flask, request, render_template
from operators import add, subtract, multiply, divide

# Initialisation de l'application Flask
app = Flask(__name__)

# Association entre symboles d'opération et fonctions correspondantes.
# Cette approche permet un appel dynamique selon l'opérateur détecté.
OPS = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide,
}


def calculate(expr: str):
    """
    Analyse et évalue une expression mathématique simple.
    L'expression doit contenir exactement un opérateur parmi +, -, *, /
    et deux opérandes numériques.
    Parameters:
        expr (str): Expression mathématique saisie (ex: "5+3")
    Returns:
        float: Résultat de l'opération
    Raises:
        ValueError: Si l'expression est vide, invalide ou mal formatée.
    """

    # Vérification que l'expression est une chaîne valide
    if not expr or not isinstance(expr, str):
        raise ValueError("empty expression")

    # Suppression des espaces pour simplifier l'analyse
    s = expr.replace(" ", "")

    op_pos = -1
    op_char = None

    # Recherche d'un unique opérateur
    for i, ch in enumerate(s):
        if ch in OPS:
            if op_pos != -1:# On limite volontairement à une seule opération pour éviter les expressions complexes
                raise ValueError("only one operator is allowed")
            op_pos = i
            op_char = ch

    # Vérification du positionnement de l'opérateur
    if op_pos <= 0 or op_pos >= len(s) - 1:
        raise ValueError("invalid expression format")

    left = s[:op_pos]
    right = s[op_pos+1:]

    try:
        a = float(left)
        b = float(right)
    except ValueError:
        raise ValueError("operands must be numbers")

    return OPS[op_char](a, b)


@app.route('/', methods=['GET', 'POST'])
def index():
    
    """
        Route principale de l'application.
        - GET : affiche l'interface
        - POST : traite l'expression saisie
        Returns:
            HTML rendu avec le résultat ou un message d'erreur.
    """
    
    result = ""
    if request.method == 'POST':
        # Récupération de l'expression depuis le formulaire
        expression = request.form.get('display', '')
        try:
            result = calculate(expression)
        except Exception as e:
            result = f"Error: {e}"
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)