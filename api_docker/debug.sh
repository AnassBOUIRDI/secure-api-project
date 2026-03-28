#!/bin/bash

echo "=== Diagnostic Docker Swarm ==="
echo ""

echo "1. Services en cours d'exécution:"
docker service ls
echo ""

echo "2. Détails du service securestack_api:"
docker service inspect securestack_api --pretty 2>/dev/null || echo "Service non trouvé"
echo ""

echo "3. Tâches du service:"
docker service ps securestack_api
echo ""

echo "4. Logs récents (20 dernières lignes):"
docker service logs securestack_api --tail 20 2>/dev/null || echo "Impossible de récupérer les logs"
echo ""

echo "5. Ports publiés:"
docker service inspect securestack_api --format '{{range .Endpoint.Ports}}{{.PublishedPort}}->{{.TargetPort}}/{{.Protocol}} {{end}}' 2>/dev/null || echo "Aucun port publié"
echo ""

echo "6. Test de connexion directe au conteneur:"
CONTAINER_ID=$(docker ps --filter "name=securestack_api" --format "{{.ID}}" | head -1)
if [ -n "$CONTAINER_ID" ]; then
    echo "Conteneur trouvé: $CONTAINER_ID"
    echo "Test depuis l'intérieur du conteneur:"
    docker exec $CONTAINER_ID curl -s http://localhost:5000/ 2>/dev/null || echo "Impossible de tester depuis le conteneur"
else
    echo "Aucun conteneur trouvé"
fi
echo ""

echo "7. Vérification du secret:"
docker secret inspect api_key_secret 2>/dev/null || echo "Secret non trouvé"
echo ""

echo "=== Fin du diagnostic ==="

