# Solution : API Flask avec Authentification API Key

## Installation

```bash
pip install -r requirements.txt

# Créer le fichier .env (choisir une option):

# Option 1: Utiliser le script Python
python create_env.py

# Option 2: Utiliser le script shell
./setup.sh

# Option 3: Créer manuellement
cp env_example.txt .env

# IMPORTANT: Éditer .env et remplacer 'your-secret-api-key-here' par votre clé
# Exemple: API_KEY=ma-cle-secrete-123

# Démarrer l'API
python app.py
```

## Utilisation

L'API démarre sur `http://localhost:5000`

### Routes

- `GET /` : Route publique
- `GET /secure-data` : Route protégée (nécessite header `x-api-key`)

### Exemple de requête

```bash
curl -H "x-api-key: votre-cle-api" http://localhost:5000/secure-data
```

## Test

```bash
python test_request.py
```

