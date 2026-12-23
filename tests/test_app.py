import pytest

from app.app import PRIX, app, variation_suspecte


@pytest.fixture(autouse=True)
def reset():
    avant = dict(PRIX)
    yield
    PRIX.clear()
    PRIX.update(avant)


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_changement_normal(client):
    r = client.post("/articles/fig-star-wars-1/prix", json={"prix": 130})
    assert r.status_code == 200
    assert r.get_json()["ancien_prix"] == 120.0
    assert r.get_json()["alerte_fraude"] is False


def test_changement_suspect(client):
    r = client.post("/articles/fig-star-wars-1/prix", json={"prix": 1200})
    assert r.get_json()["alerte_fraude"] is True


@pytest.mark.parametrize("corps", [{}, {"prix": -3}, {"prix": "cher"}, {"prix": True}])
def test_prix_invalide(client, corps):
    assert client.post("/articles/fig-star-wars-1/prix", json=corps).status_code == 400


def test_article_inconnu(client):
    assert client.get("/articles/nope/prix").status_code == 404


def test_variation_suspecte():
    assert variation_suspecte(100, 160) is True
    assert variation_suspecte(100, 120) is False
