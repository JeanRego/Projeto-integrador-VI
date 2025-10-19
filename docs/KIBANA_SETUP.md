# 📊 Kibana - Guia de Configuração

## 🎯 O que é o Kibana?

Kibana é uma interface de visualização de dados para o Elasticsearch que permite:
- 📈 Criar dashboards personalizados
- 🔍 Explorar dados em tempo real
- 📊 Criar visualizações interativas
- 🔧 Executar queries direto no Elasticsearch

---

## 🚀 Acessando o Kibana

### 1. Verificar se está rodando
```bash
# Ver status
docker service ls | grep kibana

# Deve mostrar: 1/1 replicas
```

### 2. Acessar a interface
Abra seu navegador em: **http://localhost:5601**

> ⏰ **Nota**: O Kibana leva ~30-60 segundos para iniciar na primeira vez

---

## ⚙️ Configuração Inicial

### 1. Criar Index Pattern

Ao acessar o Kibana pela primeira vez:

1. Clique em **"Explore on my own"** (pular tutorial)
2. No menu lateral, vá em: **☰ Menu** → **Stack Management** → **Index Patterns**
3. Clique em **"Create index pattern"**
4. Configure:
   - **Index pattern name**: `sensor_alerts*`
   - Clique em **"Next step"**
   - **Time field**: Selecione `data_hora`
   - Clique em **"Create index pattern"**

✅ Pronto! Agora você pode explorar os dados.

---

## 🔍 Explorando Dados

### Discover - Visualizar Alertas em Tempo Real

1. No menu lateral: **☰ Menu** → **Discover**
2. Você verá todos os alertas em uma timeline
3. Use a barra de busca para filtrar:
   ```
   titulo: "Alerta!"
   ```

### Funções úteis:
- **Filtros rápidos**: Clique em qualquer campo para filtrar
- **Time Range**: Ajuste no canto superior direito (últimas 15min, 1h, 24h, etc)
- **Refresh**: Configure auto-refresh para ver dados em tempo real

---

## 📊 Criando Visualizações

### 1. Gráfico de Alertas por Hora

1. **☰ Menu** → **Visualize Library** → **Create visualization**
2. Escolha: **"Vertical bar"**
3. Configure:
   - **Metrics**: Count
   - **Buckets**:
     - **X-axis**: Date Histogram
     - **Field**: data_hora
     - **Interval**: 1 hour
4. Clique em **"Update"** e depois **"Save"**

### 2. Métrica de Total de Alertas

1. **Create visualization** → **"Metric"**
2. **Metrics**: Count
3. **Save** com nome: "Total de Alertas"

### 3. Tabela de Alertas Recentes

1. **Create visualization** → **"Data table"**
2. Configure colunas:
   - titulo
   - data_hora
   - created_at
3. **Buckets** → **Split rows**:
   - **Aggregation**: Terms
   - **Field**: titulo.keyword
4. **Save**

---

## 🎨 Criando um Dashboard

### 1. Criar Dashboard

1. **☰ Menu** → **Dashboard** → **Create dashboard**
2. Clique em **"Add from library"**
3. Adicione as visualizações que você criou:
   - Gráfico de barras
   - Métrica total
   - Tabela de alertas
4. Organize os painéis arrastando e redimensionando
5. **Save dashboard** com nome: "Monitoramento de Sensores"

### 2. Dashboard Sugerido

Crie um dashboard com:
- 📊 Gráfico de alertas ao longo do tempo (topo)
- 🔢 Métricas:
  - Total de alertas
  - Alertas na última hora
  - Alertas nas últimas 24h
- 📋 Tabela com alertas mais recentes (fundo)

---

## 🔧 Dev Tools - Queries Elasticsearch

Acesse: **☰ Menu** → **Dev Tools** → **Console**

### Queries Úteis:

```json
# Ver todos os alertas
GET sensor_alerts/_search
{
  "size": 100,
  "sort": [
    { "data_hora": "desc" }
  ]
}

# Buscar por título
GET sensor_alerts/_search
{
  "query": {
    "match": {
      "titulo": "Sensor ativado"
    }
  }
}

# Contar alertas por hora (agregação)
GET sensor_alerts/_search
{
  "size": 0,
  "aggs": {
    "alertas_por_hora": {
      "date_histogram": {
        "field": "data_hora",
        "fixed_interval": "1h"
      }
    }
  }
}

# Alertas das últimas 24 horas
GET sensor_alerts/_search
{
  "query": {
    "range": {
      "data_hora": {
        "gte": "now-24h"
      }
    }
  }
}

# Estatísticas
GET sensor_alerts/_stats

# Saúde do índice
GET _cluster/health
GET sensor_alerts/_count
```

---

## 📈 Exemplos de Visualizações Avançadas

### 1. Heatmap de Alertas por Dia/Hora

1. **Create visualization** → **"Heat map"**
2. Configure:
   - **Metrics**: Count
   - **Rows**: Date Histogram (field: data_hora, interval: 1 day)
   - **Columns**: Date Histogram (field: data_hora, interval: 1 hour)

### 2. Timeline de Alertas

1. **Create visualization** → **"Timeline"** (TSVB)
2. Configure série temporal com contagem de alertas
3. Adicione threshold lines para valores importantes

---

## 🚀 Dicas e Boas Práticas

### Performance
- ⚡ Use filtros de tempo para limitar os dados carregados
- 🔄 Configure refresh automático (ex: 10s, 30s, 1min)
- 💾 Salve suas visualizações e dashboards favoritos

### Organização
- 📁 Crie dashboards temáticos (real-time, histórico, análise)
- 🏷️ Use tags para organizar visualizações
- 📝 Documente dashboards com Markdown panels

### Alertas (Kibana Alerting - se habilitado)
- 🔔 Configure alertas baseados em thresholds
- 📧 Integre com email ou Slack
- ⚠️ Monitore anomalias

---

## 🔍 Troubleshooting

### Kibana não carrega
```bash
# Verificar logs
docker service logs iot-platform_kibana --tail 50

# Reiniciar
docker service update --force iot-platform_kibana
```

### Index Pattern não aparece
- Certifique-se de que há dados no Elasticsearch
- Verifique: http://localhost:9200/sensor_alerts/_count

### Visualizações em branco
- Ajuste o Time Range (canto superior direito)
- Verifique se o campo de timestamp está correto

---

## 📚 Recursos Adicionais

- [Kibana Documentation](https://www.elastic.co/guide/en/kibana/current/index.html)
- [Kibana Query Language (KQL)](https://www.elastic.co/guide/en/kibana/current/kuery-query.html)
- [Dashboard Examples](https://www.elastic.co/guide/en/kibana/current/dashboard.html)

---

## 🎉 Próximos Passos

1. ✅ Criar Index Pattern
2. ✅ Explorar dados no Discover
3. ✅ Criar suas primeiras visualizações
4. ✅ Montar um dashboard completo
5. 🚀 Compartilhar com sua equipe!

**Acesse agora**: http://localhost:5601

