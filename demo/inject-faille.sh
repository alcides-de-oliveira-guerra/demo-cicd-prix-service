#!/usr/bin/env bash
# Ajoute une faille volontaire (injection de commande) pour montrer la barrière SAST.
# Usage : demo/inject-faille.sh puis git commit et git push sur la branche demo/faille.
set -euo pipefail
cd "$(dirname "$0")/.."
cat >> app/app.py <<'PY'


import subprocess


@app.get("/debug/ping/<hote>")
def debug_ping(hote):
    subprocess.call("ping -c1 " + hote, shell=True)
    return jsonify(ok=True)
PY
echo "Faille ajoutée dans app/app.py"
