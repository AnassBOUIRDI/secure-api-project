#!/bin/bash

# Script de test pour l'API Flask déployée avec Docker Swarm

BASE_URL="http://localhost:5000"
API_KEY="your-secret-api-key-here"

echo "=== Tests de l'API Flask avec Docker Swarm ==="
echo ""

# Test 1: Route publique
echo "Test 1: Route publique (GET /)"
response=$(curl -s -w "\nHTTP_CODE:%{http_code}" "$BASE_URL/")
http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
body=$(echo "$response" | sed '/HTTP_CODE/d')
echo "Status Code: $http_code"
echo "Response: $body"
echo ""

# Test 2: Route sécurisée sans clé
echo "Test 2: Route sécurisée sans clé (doit échouer avec 401)"
response=$(curl -s -w "\nHTTP_CODE:%{http_code}" "$BASE_URL/secure-data")
http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
body=$(echo "$response" | sed '/HTTP_CODE/d')
echo "Status Code: $http_code"
echo "Response: $body"
echo ""

# Test 3: Route sécurisée avec mauvaise clé
echo "Test 3: Route sécurisée avec mauvaise clé (doit échouer avec 403)"
response=$(curl -s -w "\nHTTP_CODE:%{http_code}" -H "x-api-key: wrong-key" "$BASE_URL/secure-data")
http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
body=$(echo "$response" | sed '/HTTP_CODE/d')
echo "Status Code: $http_code"
echo "Response: $body"
echo ""

# Test 4: Route sécurisée avec bonne clé
echo "Test 4: Route sécurisée avec bonne clé (doit réussir avec 200)"
echo "Note: Utilisez la clé définie dans votre secret Docker"
response=$(curl -s -w "\nHTTP_CODE:%{http_code}" -H "x-api-key: $API_KEY" "$BASE_URL/secure-data")
http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
body=$(echo "$response" | sed '/HTTP_CODE/d')
echo "Status Code: $http_code"
echo "Response: $body"
echo ""

echo "=== Fin des tests ==="
echo ""
echo "Pour utiliser votre propre clé API, modifiez la variable API_KEY dans ce script"
echo "ou utilisez directement:"
echo "  curl -H \"x-api-key: VOTRE_CLE\" http://localhost:5000/secure-data"

