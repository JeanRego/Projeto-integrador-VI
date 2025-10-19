# 🚀 Guia Rápido de Início

> **💡 Dica:** Use **Docker Compose** para desenvolvimento/testes (mais simples, 1 réplica).  
> Use **Docker Swarm** para produção (múltiplas réplicas, autoscaling).

## Instalação em 3 Passos

### 1. Iniciar os Serviços

```bash
# Com Docker Compose (RECOMENDADO para começar)
docker compose up -d

# OU com Docker Swarm (produção - múltiplas réplicas)
./infrastructure/deploy.sh
```

### 2. Verificar se está funcionando

```bash
# Testar health check
curl http://localhost:8000/health

# Deve retornar:
# {"status":"healthy","database":"connected","elasticsearch":"connected",...}
```

### 3. Enviar seu primeiro alerta

```bash
curl -X POST http://localhost:8000/api/sensors/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "sensor_id": "SENSOR-001",
    "titulo": "Alerta! Sensor ativado",
    "data_hora": "2025-10-19 14:30:00"
  }'
```

## 📊 Acessar o Dashboard

Abra seu navegador em: **http://localhost:3000**

Você verá:
- ✅ Total de alertas
- ✅ Alertas da última hora
- ✅ Alertas das últimas 24h
- ✅ Gráfico de alertas ao longo do tempo
- ✅ Tabela com todos os alertas

## 🤖 Testar com o Simulador

```bash
# Execute o simulador
python3 docs/sensor-simulator.py

# Escolha a opção 4 para um teste rápido
# Ou opção 1 para simulação contínua
```

## 🔧 Formato do Payload

**Formato EXATO que seu sensor deve enviar:**

```json
{
  "titulo": "Alerta! Sensor ativado",
  "data_hora": "2025-10-19 14:30:00"
}
```

**Importante:** 
- `data_hora` deve estar no formato `YYYY-MM-DD HH:MM:SS`
- Ambos os campos são obrigatórios

## 📡 Endpoints Principais

| Ação | Método | Endpoint | Exemplo |
|------|--------|----------|---------|
| Enviar alerta | POST | `/api/sensors/alerts` | Ver acima |
| Listar alertas | GET | `/api/sensors/alerts` | `curl http://localhost:8000/api/sensors/alerts` |
| Estatísticas | GET | `/api/sensors/stats` | `curl http://localhost:8000/api/sensors/stats` |
| Health check | GET | `/health` | `curl http://localhost:8000/health` |

## 🐍 Exemplo Python para Integração

Salve como `send_alert.py`:

```python
import requests
import time

API_URL = "http://localhost:8000/api/sensors/alerts"

def enviar_alerta():
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    
    payload = {
        "titulo": "Alerta! Sensor ativado",
        "data_hora": timestamp
    }
    
    response = requests.post(API_URL, json=payload)
    
    if response.status_code == 201:
        print(f"✅ Alerta enviado: {response.json()}")
    else:
        print(f"❌ Erro: {response.status_code}")

# Usar no seu código
enviar_alerta()
```

## 🔍 Verificar Logs

```bash
# Logs da API
docker compose logs -f api

# Logs do Frontend
docker compose logs -f frontend

# Logs do Banco
docker compose logs -f db
```

## 🛑 Parar os Serviços

```bash
# Docker Compose
docker compose down

# Docker Swarm
docker stack rm iot-platform
```

## ⚠️ Troubleshooting

### Problema: API não responde

```bash
# Verificar se o container está rodando
docker ps

# Ver logs para erros
docker compose logs api
```

### Problema: Erro de conexão com banco

```bash
# Verificar se o PostgreSQL está rodando
docker ps | grep postgres

# Reiniciar o banco
docker compose restart db
```

### Problema: Frontend não carrega

```bash
# Verificar se está rodando
docker ps | grep frontend

# Reconstruir o frontend
docker compose up -d --build frontend
```

## 📚 Próximos Passos

1. ✅ Leia o [README.md](README.md) completo
2. ✅ Explore a API interativa: http://localhost:8000/docs
3. ✅ Teste o simulador: `python3 docs/sensor-simulator.py`
4. ✅ Configure seu sensor real para enviar alertas
5. ✅ Monitore o dashboard em tempo real

## 🎯 Dica: Teste de Carga

Quer testar se o sistema aguenta muitos alertas?

```bash
python3 docs/load-test-example.py
```

Escolha a opção de teste de stress!

## 📞 Precisa de Ajuda?

- 📖 Documentação completa: [README.md](README.md)
- 🔧 API Docs interativa: http://localhost:8000/docs
- 📊 Dashboard: http://localhost:3000

---

**Pronto! Sua plataforma IoT está funcionando! 🎉**

