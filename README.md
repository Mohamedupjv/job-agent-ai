# Job Agent IA

Première version de l'API de l'agent de candidature. Aucune candidature n'est envoyée à cette étape.

## Démarrer en local

```bash
python -m venv .venv
# Activer l'environnement virtuel
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- `GET /` : état général
- `GET /health` : vérification de santé
- `GET /preferences` : critères de recherche
- `GET /docs` : documentation interactive

## Déploiement Render

Connecter le dépôt GitHub privé à Render et choisir **New > Blueprint** pour utiliser `render.yaml`.

Le service gratuit peut se mettre en veille et ne suffit pas à garantir un agent permanent. La recherche toutes les quatre heures sera ajoutée via un mécanisme de planification lors d'une étape ultérieure.
