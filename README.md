# Projet Pédagogique : API Flask avec Authentification API Key

Ce projet contient un exercice pratique sur l'authentification par API Key dans Flask.

## Structure

- **TP/** : Version incomplète à compléter (contient des TODO)
- **SOLUTION/** : Version complète et fonctionnelle

## Objectif

Créer une API Flask qui protège certaines routes avec une authentification par API Key via header HTTP.

## Installation

```bash
cd TP  # ou SOLUTION
pip install -r requirements.txt
# Renommer env_example.txt en .env.example si nécessaire, puis:
cp .env.example .env  # ou: cp env_example.txt .env
# Éditer .env et ajouter votre API_KEY
python app.py
```

## Test

```bash
python test_request.py
```

