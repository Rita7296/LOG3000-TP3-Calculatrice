"""
Module principal de l'application Flask.
Ce module :
- Initialise l'application Flask
- Définit les routes HTTP
- Analyse et évalue les expressions mathématiques saisies par l'utilisateur
"""

from flask import Flask, request, render_template
from operators import add, subtract, multiply, divide

# Création de l'instance Flask.
# Le nom __name__ permet à Flask de localiser les templates et fichiers statiques
# relativement à ce module.
app = Flask(__name__)

# Table de correspondance opérateur -> fonction.
# Cette approche évite une cascade de if/elif et permet d'ajouter
# facilement de nouveaux opérateurs sans modifier la logique de parsing.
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
    et deux opérandes numériques. Cette limitation volontaire simplifie
    le parsing et évite les ambiguïtés liées à la priorité des opérateurs.

    :param str expr: Expression mathématique saisie (ex: "5+3")
    :return: Résultat de l'opération
    :rtype: float
    :raises ValueError: Si l'expression est vide, invalide ou mal formatée
    """

    # Vérification préalable : on rejette les entrées nulles ou non-chaînes
    # pour éviter des comportements indéfinis plus loin.
    if not expr or not isinstance(expr, str):
        raise ValueError("empty expression")

    # Suppression des espaces pour normaliser l'entrée.
    # Cela permet à l'utilisateur de saisir "5 + 3" ou "5+3" indifféremment.
    s = expr.replace(" ", "")

    op_pos = -1
    op_char = None

    # Parcours linéaire pour trouver l'unique opérateur.
    # On commence à l'index 0 car un opérateur en position 0 (ex: "+5")
    # serait un signe, pas une opération binaire valide.
    for i, ch in enumerate(s):
        if ch in OPS:
            if op_pos != -1:
                # On interdit plusieurs opérateurs pour éviter les expressions
                # complexes nécessitant une gestion de priorité (ex: 2+3*4).
                raise ValueError("only one operator is allowed")
            op_pos = i
            op_char = ch

    # L'opérateur doit se trouver entre deux opérandes.
    # Position <= 0 signifie qu'il n'y a pas d'opérande gauche valide.
    # Position >= len-1 signifie qu'il n'y a pas d'opérande droite.
    if op_pos <= 0 or op_pos >= len(s) - 1:
        raise ValueError("invalid expression format")

    left = s[:op_pos]
    right = s[op_pos+1:]

    # Conversion en float pour permettre les calculs décimaux.
    # En cas d'échec, l'utilisateur a saisi un opérande non numérique.
    try:
        a = float(left)
        b = float(right)
    except ValueError:
        raise ValueError("operands must be numbers")

    # Appel dynamique de la fonction correspondant à l'opérateur.
    # Cela évite un switch/case et centralise la logique dans le dictionnaire OPS.
    return OPS[op_char](a, b)


@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Route principale de l'application.

    Cette route gère à la fois l'affichage initial (GET) et le traitement
    des calculs (POST). Ce choix de design regroupe toute la logique UI
    dans une seule route, simplifiant la navigation.

    :return: Page HTML rendue avec le résultat ou un message d'erreur
    :rtype: str (HTML)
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