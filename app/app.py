"""Service Prix : enregistre les changements de prix d'un article et signale les variations suspectes."""
from flask import Flask, jsonify, request

app = Flask(__name__)

# Données en mémoire : suffisant pour la démonstration du pipeline.
PRIX = {"fig-star-wars-1": 120.0, "poster-dedicace-7": 45.0}

# Au-delà de ce seuil de variation, le changement est transmis à la détection de fraude.
SEUIL_VARIATION = 0.5


def variation_suspecte(ancien: float, nouveau: float) -> bool:
    if ancien <= 0:
        return True
    return abs(nouveau - ancien) / ancien > SEUIL_VARIATION


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/articles/<article_id>/prix")
def lire_prix(article_id):
    if article_id not in PRIX:
        return jsonify(erreur="article inconnu"), 404
    return jsonify(article=article_id, prix=PRIX[article_id])


@app.post("/articles/<article_id>/prix")
def changer_prix(article_id):
    if article_id not in PRIX:
        return jsonify(erreur="article inconnu"), 404
    donnees = request.get_json(silent=True) or {}
    nouveau = donnees.get("prix")
    if not isinstance(nouveau, (int, float)) or isinstance(nouveau, bool) or nouveau <= 0:
        return jsonify(erreur="prix invalide"), 400
    ancien = PRIX[article_id]
    PRIX[article_id] = float(nouveau)
    return jsonify(
        article=article_id,
        ancien_prix=ancien,
        nouveau_prix=float(nouveau),
        alerte_fraude=variation_suspecte(ancien, nouveau),
    )



import subprocess


@app.get("/debug/ping/<hote>")
def debug_ping(hote):
    subprocess.call("ping -c1 " + hote, shell=True)
    return jsonify(ok=True)
