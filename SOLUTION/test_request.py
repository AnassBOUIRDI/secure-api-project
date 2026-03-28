import requests
from dotenv import load_dotenv
import os

# Charger les variables d'environnement
load_dotenv()

BASE_URL = "http://127.0.0.1:5000"  # Utiliser 127.0.0.1 au lieu de localhost pour plus de fiabilité

def safe_json_response(response):
    """
    Essaie de parser la réponse en JSON, sinon retourne le texte brut.
    """
    try:
        return response.json()
    except (ValueError, requests.exceptions.JSONDecodeError):
        return response.text if response.text else "(réponse vide)"

def check_api_running():
    """
    Vérifie si l'API est accessible.
    """
    try:
        response = requests.get(f"{BASE_URL}/", timeout=3)
        # Si on obtient une réponse (même un code d'erreur), l'API est accessible
        # On vérifie juste qu'on n'a pas une réponse vide suspecte
        if response.status_code == 403 and not response.text and len(response.content) == 0:
            # Cas suspect : 403 avec réponse complètement vide
            return False
        # Si on a une réponse, même avec un code d'erreur, l'API répond
        return True
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
        # Pas de connexion = API non accessible
        return False
    except Exception:
        # Autre erreur = on considère que l'API n'est pas accessible
        return False

def test_home():
    """
    Test de la route publique.
    """
    print("Test 1: Route publique (GET /)")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        print(f"Status Code: {response.status_code}")
        
        # Détecter si l'API n'est pas vraiment accessible
        if response.status_code == 403 and not response.text:
            print("⚠️  ATTENTION: Status 403 avec réponse vide")
            print("   L'API Flask ne semble pas être démarrée.")
            print("   Démarrez l'API avec: python app.py\n")
            return
        
        print(f"Response: {safe_json_response(response)}\n")
    except requests.exceptions.ConnectionError:
        print(f"❌ ERREUR: Impossible de se connecter à {BASE_URL}")
        print("   Assurez-vous que l'API Flask est démarrée dans un autre terminal:")
        print("   cd SOLUTION && python app.py\n")
    except Exception as e:
        print(f"❌ ERREUR: {e}\n")

def test_secure_data_no_key():
    """
    Test sans API Key (doit retourner 401).
    """
    print("Test 2: Route sécurisée sans clé (doit échouer avec 401)")
    try:
        response = requests.get(f"{BASE_URL}/secure-data", timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {safe_json_response(response)}\n")
    except requests.exceptions.ConnectionError:
        print(f"ERREUR: Impossible de se connecter à {BASE_URL}\n")
    except Exception as e:
        print(f"ERREUR: {e}\n")

def test_secure_data_wrong_key():
    """
    Test avec une mauvaise API Key (doit retourner 403).
    """
    print("Test 3: Route sécurisée avec mauvaise clé (doit échouer avec 403)")
    try:
        headers = {"x-api-key": "wrong-key"}
        response = requests.get(f"{BASE_URL}/secure-data", headers=headers, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {safe_json_response(response)}\n")
    except requests.exceptions.ConnectionError:
        print(f"ERREUR: Impossible de se connecter à {BASE_URL}\n")
    except Exception as e:
        print(f"ERREUR: {e}\n")

def test_secure_data_correct_key():
    """
    Test avec la bonne API Key (doit retourner 200).
    """
    print("Test 4: Route sécurisée avec bonne clé (doit réussir avec 200)")
    api_key = os.getenv('API_KEY')
    if not api_key:
        print("ERREUR: API_KEY non définie dans .env\n")
        return
    
    try:
        headers = {"x-api-key": api_key}
        response = requests.get(f"{BASE_URL}/secure-data", headers=headers, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {safe_json_response(response)}\n")
    except requests.exceptions.ConnectionError:
        print(f"ERREUR: Impossible de se connecter à {BASE_URL}\n")
    except Exception as e:
        print(f"ERREUR: {e}\n")

if __name__ == '__main__':
    print("=== Tests de l'API ===\n")
    
    # Vérifier si l'API est accessible avant de lancer les tests
    print("Vérification de l'accessibilité de l'API...")
    if not check_api_running():
        print("⚠️  L'API Flask ne semble pas être accessible sur http://127.0.0.1:5000")
        print("\n📋 Pour démarrer l'API:")
        print("   1. Ouvrez un nouveau terminal")
        print("   2. cd SOLUTION")
        print("   3. python app.py")
        print("\n   Les tests vont quand même s'exécuter pour diagnostiquer le problème.\n")
    else:
        print("✓ API accessible\n")
    
    test_home()
    test_secure_data_no_key()
    test_secure_data_wrong_key()
    test_secure_data_correct_key()
    
    print("=== Fin des tests ===")

