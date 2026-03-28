# TP : API Flask avec Authentification API Key

## Objectif

Compléter le code pour créer une API Flask avec authentification par API Key.

## Routes à implémenter

- `GET /` : Retourne `{"message": "API running"}`
- `GET /secure-data` : Nécessite une API Key valide dans le header `x-api-key`

## Comportement attendu

- Si la clé est absente → 401
- Si la clé est incorrecte → 403
- Si la clé est correcte → `{"data": "Accès autorisé"}`

## Instructions

1. Compléter `app.py` en suivant les TODO
2. Compléter `test_request.py` pour tester l'API
3. Renommer `env_example.txt` en `.env.example` puis créer un fichier `.env` à partir de `.env.example`
4. Tester avec `python test_request.py`

