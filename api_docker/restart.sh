#!/bin/bash

echo "=== Arrêt du stack Docker Swarm ==="
docker stack rm securestack

echo ""
echo "Attente de l'arrêt complet (5 secondes)..."
sleep 5

echo ""
echo "=== Redéploiement du stack ==="
docker stack deploy -c docker-compose.yml securestack

echo ""
echo "=== Vérification du service ==="
sleep 3
docker service ls | grep securestack

echo ""
echo "=== Logs du service (10 dernières lignes) ==="
docker service logs securestack_api --tail 10

echo ""
echo "=== Fin ==="
echo "Le service devrait être accessible sur http://localhost:5000"

