from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os

# TODO: Charger les variables d'environnement depuis le fichier .env
# Utiliser load_dotenv()

app = Flask(__name__)

# TODO: Lire la clé API depuis la variable d'environnement API_KEY
# Utiliser os.getenv('API_KEY')
API_KEY = None  # À remplacer


@app.route('/', methods=['GET'])
def home():
    """
    Route publique qui retourne un message de confirmation.
    """
    # TODO: Retourner {"message": "API running"}
    pass


@app.route('/secure-data', methods=['GET'])
def secure_data():
    """
    Route protégée qui nécessite une API Key valide.
    """
    # TODO: Récupérer le header x-api-key depuis la requête
    # Utiliser request.headers.get('x-api-key')
    api_key_header = None  # À remplacer
    
    # TODO: Vérifier si la clé est absente
    # Si absente, retourner 401 avec {"error": "API key missing"}
    
    # TODO: Vérifier si la clé est incorrecte
    # Si incorrecte, retourner 403 avec {"error": "Invalid API key"}
    
    # TODO: Si la clé est correcte, retourner 200 avec {"data": "Accès autorisé"}
    pass


if __name__ == '__main__':
    app.run(debug=True, port=5000)

