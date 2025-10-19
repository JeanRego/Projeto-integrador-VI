# 🔧 Troubleshooting - Resolução de Problemas

## Problemas Comuns e Soluções

### 1. ⚠️ "port is already allocated"

**Problema:** A porta 8000, 3000 ou 5432 já está em uso.

**Solução:**
```bash
# Ver o que está usando a porta
sudo lsof -i :8000
sudo lsof -i :3000
sudo lsof -i :5432

# Parar containers existentes
docker compose down

# Ou matar o processo que está usando a porta
sudo kill -9 <PID>
```

---

### 2. ⚠️ "network not manually attachable"

**Problema:** Docker Swarm ativado conflitando com Docker Compose.

**Solução:**
```bash
# Deixar o Swarm (se não estiver usando)
docker swarm leave --force

# Limpar networks antigas
docker network prune -f

# Reiniciar
docker compose up -d
```

---

### 3. ⚠️ API não responde ou erro 500

**Problema:** Banco de dados ou Elasticsearch não estão prontos.

**Solução:**
```bash
# Ver logs da API
docker compose logs api

# Ver logs do PostgreSQL
docker compose logs db

# Ver logs do Elasticsearch
docker compose logs elasticsearch

# Aguardar alguns segundos e tentar novamente
# O Elasticsearch pode levar até 30 segundos para iniciar
```

---

### 4. ⚠️ "Failed to solve: process did not complete successfully"

**Problema:** Erro durante o build do Docker.

**Solução:**
```bash
# Limpar cache do Docker
docker builder prune -f

# Rebuild forçando sem cache
docker compose build --no-cache

# Subir novamente
docker compose up -d
```

---

### 5. ⚠️ Frontend não carrega ou "Cannot GET /"

**Problema:** Build do Next.js falhou ou não completou.

**Solução:**
```bash
# Ver logs do frontend
docker compose logs frontend

# Rebuild do frontend
docker compose up -d --build frontend

# Se persistir, verificar se há erros no código TypeScript
```

---

### 6. ⚠️ "You must have 'aiohttp' installed"

**Problema:** Dependência faltando no backend.

**Solução:**
```bash
# Já está corrigido no requirements.txt
# Rebuild da API
docker compose up -d --build api
```

---

### 7. ⚠️ Elasticsearch não inicia (exit code 137)

**Problema:** Memória insuficiente.

**Solução 1 - Aumentar memória do Docker:**
```bash
# No Docker Desktop: Settings > Resources > Memory > 4GB ou mais
```

**Solução 2 - Reduzir uso de memória do Elasticsearch:**
```yaml
# No docker-compose.yml, mudar:
- "ES_JAVA_OPTS=-Xms256m -Xmx256m"  # Em vez de 512m
```

---

### 8. ⚠️ Banco de dados não conecta

**Problema:** PostgreSQL não está pronto ou credenciais erradas.

**Solução:**
```bash
# Verificar se o container está rodando
docker ps | grep postgres

# Testar conexão manual
docker exec -it pi-6-db-1 psql -U postgres -d iot_platform

# Se não existir, recriar volumes
docker compose down -v
docker compose up -d
```

---

### 9. ⚠️ "package-lock.json not found"

**Problema:** Lockfile do NPM ausente.

**Solução:**
```bash
cd frontend
npm install --package-lock-only
cd ..
docker compose up -d --build frontend
```

---

### 10. ⚠️ Containers param mas ficam em estado "Restarting"

**Problema:** Erro de inicialização contínuo.

**Solução:**
```bash
# Ver logs detalhados
docker compose logs --tail=50 <nome-do-serviço>

# Verificar health dos containers
docker compose ps

# Reiniciar tudo limpo
docker compose down
docker compose up -d
```

---

## 🧹 Limpeza Completa

Se nada funcionar, faça uma limpeza completa:

```bash
# 1. Parar tudo
docker compose down -v

# 2. Remover imagens antigas
docker rmi iot-platform-api:latest
docker rmi iot-platform-frontend:latest

# 3. Limpar tudo (CUIDADO: remove TODOS os containers/volumes/redes não usados)
docker system prune -a --volumes -f

# 4. Rebuild completo
docker compose build --no-cache
docker compose up -d
```

---

## 🔍 Comandos Úteis para Diagnóstico

```bash
# Ver todos os containers rodando
docker ps

# Ver uso de recursos
docker stats

# Ver logs em tempo real
docker compose logs -f

# Ver logs de um serviço específico
docker compose logs -f api

# Entrar no container da API
docker exec -it pi-6-api-3 bash

# Entrar no PostgreSQL
docker exec -it pi-6-db-1 psql -U postgres -d iot_platform

# Ver networks
docker network ls

# Ver volumes
docker volume ls

# Inspecionar um container
docker inspect pi-6-api-3
```

---

## 🆘 Ainda com Problemas?

1. **Verifique os requisitos:**
   - Docker 20.10+ instalado
   - Docker Compose 2.0+ instalado
   - Portas 8000, 3000, 5432, 9200 livres
   - Pelo menos 4GB de RAM disponível

2. **Consulte a documentação:**
   - [README.md](README.md) - Documentação completa
   - [QUICK_START.md](QUICK_START.md) - Guia rápido

3. **Verifique os logs:**
   ```bash
   docker compose logs --tail=100
   ```

4. **Health check:**
   ```bash
   curl http://localhost:8000/health
   ```

---

## 📝 Reportar Problemas

Ao reportar um problema, inclua:

1. Comando executado
2. Saída do erro
3. Saída de `docker compose ps`
4. Saída de `docker compose logs <serviço-com-problema>`
5. Sistema operacional e versão do Docker

---

**Última atualização:** 19/10/2025

