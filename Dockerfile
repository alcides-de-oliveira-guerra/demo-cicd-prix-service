FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
# pip et setuptools ne servent plus à l'exécution : on les retire pour réduire la surface d'attaque.
RUN pip install --no-cache-dir -r requirements.txt \
 && pip uninstall -y pip setuptools wheel
COPY app ./app
RUN useradd --system --no-create-home appuser
USER appuser
EXPOSE 8000
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app.app:app"]
