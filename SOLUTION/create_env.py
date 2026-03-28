#!/usr/bin/env python3
"""
Script pour créer le fichier .env à partir de env_example.txt
"""

import shutil
import os

def create_env_file():
    """Crée le fichier .env à partir de env_example.txt"""
    
    example_file = "env_example.txt"
    env_file = ".env"
    
    if not os.path.exists(example_file):
        print(f"ERREUR: {example_file} introuvable")
        return False
    
    if os.path.exists(env_file):
        response = input(f"Le fichier {env_file} existe déjà. Voulez-vous le remplacer? (o/n): ")
        if response.lower() != 'o':
            print("Opération annulée.")
            return False
    
    try:
        shutil.copy(example_file, env_file)
        print(f"✓ Fichier {env_file} créé avec succès!")
        print(f"\nIMPORTANT: Éditez {env_file} et remplacez 'your-secret-api-key-here' par votre clé API")
        print("Exemple: API_KEY=ma-cle-secrete-123")
        return True
    except Exception as e:
        print(f"ERREUR lors de la création de {env_file}: {e}")
        return False

if __name__ == "__main__":
    create_env_file()

