from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os

# Charger les variables d'environnement depuis le fichier .env
load_dotenv()

app = Flask(__name__)

# Lire la clé API depuis la variable d'environnement API_KEY
API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError("API_KEY n'est pas définie dans le fichier .env")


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
    app.run(debug=True, port=5000)

