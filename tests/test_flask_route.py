"""
Module de tests unitaires pour les routes Flask de la calculatrice.

Ces tests vérifient le bon fonctionnement des requêtes HTTP
(GET et POST) de l'application.
"""
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import app as app_module


@pytest.fixture
def client(monkeypatch):
    """
    Fournit un client de test Flask avec un render_template mocké.

    La fonction render_template est remplacée pour éviter la dépendance
    aux fichiers HTML réels. Elle retourne une chaîne simple contenant
    le nom du template et le résultat pour faciliter les assertions.
    """
    def fake_render_template(template_name, result=""):
        return f"TEMPLATE={template_name} RESULT={result}"

    monkeypatch.setattr(app_module, "render_template", fake_render_template)

    app_module.app.config.update(TESTING=True)
    with app_module.app.test_client() as c:
        yield c


def test_get_index(client):
    """Vérifie qu'une requête GET sur '/' retourne le template index."""
    resp = client.get("/")
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "TEMPLATE=index.html" in body


def test_post_valid_expression(client):
    """Vérifie qu'un POST avec une expression valide retourne le bon résultat."""
    resp = client.post("/", data={"display": "10/2"})
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "RESULT=5.0" in body


def test_post_invalid_expression_returns_error(client):
    """Vérifie qu'un POST avec une expression invalide retourne une erreur."""
    resp = client.post("/", data={"display": "2++2"})
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "RESULT=Error:" in body
    assert "only one operator is allowed" in body


def test_post_missing_display_defaults_to_empty(client):
    """Vérifie qu'un POST sans champ 'display' retourne une erreur."""
    resp = client.post("/", data={})
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "Error:" in body
