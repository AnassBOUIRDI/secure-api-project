import requests

BASE_URL = "http://localhost:5000"

def test_home():
    """
    Test de la route publique.
    """
    # TODO: Faire une requête GET vers BASE_URL + "/"
    # Afficher le status code et la réponse
    pass

def test_secure_data_no_key():
    """
    Test sans API Key (doit retourner 401).
    """
    # TODO: Faire une requête GET vers BASE_URL + "/secure-data"
    # Sans header x-api-key
    # Afficher le status code et la réponse
    pass

def test_secure_data_wrong_key():
    """
    Test avec une mauvaise API Key (doit retourner 403).
    """
    # TODO: Faire une requête GET vers BASE_URL + "/secure-data"
    # Avec header x-api-key: "wrong-key"
    # Afficher le status code et la réponse
    pass

def test_secure_data_correct_key():
    """
    Test avec la bonne API Key (doit retourner 200).
    """
    # TODO: Lire la clé depuis le fichier .env ou la définir ici
    # Faire une requête GET vers BASE_URL + "/secure-data"
    # Avec header x-api-key contenant la bonne clé
    # Afficher le status code et la réponse
    pass

if __name__ == '__main__':
    print("=== Tests de l'API ===\n")
    
    # TODO: Appeler toutes les fonctions de test
    # test_home()
    # test_secure_data_no_key()
    # test_secure_data_wrong_key()
    # test_secure_data_correct_key()

