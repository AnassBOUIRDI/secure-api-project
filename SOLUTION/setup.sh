#!/bin/bash

# Script de configuration pour créer le fichier .env

echo "Configuration du fichier .env..."

if [ -f "env_example.txt" ]; then
    # Copier le fichier exemple
    cp env_example.txt .env
    echo "Fichier .env créé à partir de env_example.txt"
    echo ""
    echo "IMPORTANT: Éditez le fichier .env et remplacez 'your-secret-api-key-here' par votre clé API personnalisée"
    echo ""
    echo "Exemple:"
    echo "  API_KEY=ma-cle-secrete-123"
else
    echo "ERREUR: env_example.txt introuvable"
    exit 1
fi

