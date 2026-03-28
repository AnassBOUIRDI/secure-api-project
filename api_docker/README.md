# API Flask avec Docker Swarm et Docker Secrets

API Flask sécurisée avec authentification par API Key, déployée avec Docker Swarm et Docker Secrets.

## Structure

- `app.py` : Application Flask qui lit la clé depuis Docker Secret ou variable d'environnement
- `Dockerfile` : Image Docker pour l'application
- `docker-compose.yml` : Configuration Docker Swarm
- `api_key.txt` : Fichier exemple pour créer le secret Docker
- `requirements.txt` : Dépendances Python

## Déploiement avec Docker Swarm

### 1. Initialiser Docker Swarm

```bash
docker swarm init
```

### 2. Construire l'image Docker

```bash
docker build -t secure-api:latest .
```

### 3. Créer le secret Docker

Éditez d'abord `api_key.txt` avec votre clé API, puis :

```bash
docker secret create api_key_secret api_key.txt
```

### 4. Déployer le stack

```bash
docker stack deploy -c docker-compose.yml securestack
```

**Note:** Si vous modifiez le `docker-compose.yml` après le déploiement, relancez simplement cette commande. Docker Swarm mettra à jour le service automatiquement.

### 5. Vérifier le déploiement

```bash
# Voir les services
docker service ls

# Voir les logs
docker service logs securestack_api

# Voir les détails du service
docker service ps securestack_api
```

### 6. Tester l'API

```bash
# Test route publique
curl http://localhost:5000/

# Test route sécurisée (sans clé - doit échouer)
curl http://localhost:5000/secure-data

# Test route sécurisée (avec bonne clé)
curl -H "x-api-key: votre-cle-api" http://localhost:5000/secure-data
```

## Commandes utiles

### Voir les secrets

```bash
docker secret ls
```

### Inspecter un secret

```bash
docker secret inspect api_key_secret
```

### Mettre à jour le service

```bash
# Reconstruire l'image
docker build -t secure-api:latest .

# Mettre à jour le service
docker service update --image secure-api:latest securestack_api
```

### Arrêter le stack

```bash
docker stack rm securestack
```

### Supprimer le secret

```bash
docker secret rm api_key_secret
```

## Fallback

L'application lit d'abord depuis `/run/secrets/api_key_secret` (Docker Secret).
Si le fichier n'existe pas, elle utilise la variable d'environnement `API_KEY`.

## Dépannage

### L'API retourne 403 ou n'est pas accessible

1. **Vérifier que le service est en cours d'exécution :**
   ```bash
   docker service ls
   docker service ps securestack_api
   ```

2. **Vérifier les logs pour des erreurs :**
   ```bash
   docker service logs securestack_api
   ```

3. **Vérifier que le port est publié :**
   ```bash
   docker service inspect securestack_api --format '{{range .Endpoint.Ports}}{{.PublishedPort}}->{{.TargetPort}}/{{.Protocol}} {{end}}'
   ```

4. **Vérifier que le secret existe :**
   ```bash
   docker secret ls
   docker secret inspect api_key_secret
   ```

5. **Si le problème persiste, redéployer le stack :**
   ```bash
   docker stack rm securestack
   docker stack deploy -c docker-compose.yml securestack
   ```

6. **Tester depuis l'intérieur d'un conteneur :**
   ```bash
   CONTAINER_ID=$(docker ps --filter "name=securestack_api" --format "{{.ID}}" | head -1)
   docker exec $CONTAINER_ID curl http://localhost:5000/
   ```

## Notes

- Le secret Docker est monté automatiquement dans `/run/secrets/api_key_secret`
- Le secret est en lecture seule et sécurisé par Docker Swarm
- Ne commitez jamais `api_key.txt` avec une vraie clé dans le contrôle de version
- Avec certains environnements Docker (Colima, Docker Desktop), la syntaxe simple des ports fonctionne mieux que la syntaxe longue dans `deploy.ports`

