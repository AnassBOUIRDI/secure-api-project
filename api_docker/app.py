from flask import Flask, request, jsonify
import os

app = Flask(__name__)

def get_api_key():
    """
    Lit la clé API depuis Docker Secret ou variable d'environnement.
    Priorité: Docker Secret > Variable d'environnement
    """
    # Essayer de lire depuis Docker Secret
    secret_path = '/run/secrets/api_key_secret'
    
    if os.path.exists(secret_path):
        try:
            with open(secret_path, 'r') as f:
                api_key = f.read().strip()
                if api_key:
                    return api_key
        except Exception as e:
            print(f"Warning: Impossible de lire le secret Docker: {e}")
    
    # Fallback vers variable d'environnement
    api_key = os.getenv('API_KEY')
    if api_key:
        return api_key
    
    # Si aucune source n'est disponible
    raise ValueError(
        "API_KEY non trouvée. "
        "Configurez soit un Docker Secret 'api_key_secret', "
        "soit la variable d'environnement API_KEY"
    )

# Charger la clé API au démarrage
API_KEY = get_api_key()


@app.route('/', methods=['GET'])
def home():
    """
    Route publique qui retourne un message de confirmation.
    """
    return jsonify({"message": "API running"}), 200


@app.route('/secure-data', methods=['GET'])
def secure_data():
    """
    Route protégée qui nécessite une API Key valide.
    """
    # Récupérer le header x-api-key depuis la requête
    api_key_header = request.headers.get('x-api-key')
    
    # Vérifier si la clé est absente
    if not api_key_header:
        return jsonify({"error": "API key missing"}), 401
    
    # Vérifier si la clé est incorrecte
    if api_key_header != API_KEY:
        return jsonify({"error": "Invalid API key"}), 403
    
    # Si la clé est correcte, retourner les données
    return jsonify({"data": "Accès autorisé"}), 200


if __name__ == '__main__':
    # Désactiver debug en production
    app.run(host='0.0.0.0', port=5000, debug=False)

