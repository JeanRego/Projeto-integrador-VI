#!/bin/bash
# Script de deploy da plataforma IoT no Docker Swarm

echo "🚀 Iniciando deploy da Plataforma IoT"

# Verificar se o Swarm está inicializado
if ! docker info | grep -q "Swarm: active"; then
    echo "📋 Inicializando Docker Swarm..."
    docker swarm init
fi

# Build das imagens
echo "🔨 Construindo imagens Docker..."
docker build -t iot-platform-api:latest ./backend
docker build -t iot-platform-frontend:latest ./frontend

# Deploy do stack
echo "📦 Fazendo deploy do stack..."
docker stack deploy -c docker-swarm-stack.yml iot-platform

echo "✅ Deploy concluído!"
echo ""
echo "📊 Serviços disponíveis:"
docker stack services iot-platform

echo ""
echo "🌐 URLs:"
echo "   Frontend: http://localhost:3000"
echo "   API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo "   Elasticsearch: http://localhost:9200"

echo ""
echo "📈 Para monitorar os serviços:"
echo "   docker stack ps iot-platform"
echo "   docker service logs -f iot-platform_api"

echo ""
echo "🔄 Para escalar manualmente:"
echo "   docker service scale iot-platform_api=5"

