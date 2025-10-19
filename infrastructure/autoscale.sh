#!/bin/bash
# Script de Autoscaling para Docker Swarm
# Monitora CPU e memória e escala serviços automaticamente

SERVICE_NAME=${1:-"iot-platform_api"}
MIN_REPLICAS=${2:-3}
MAX_REPLICAS=${3:-10}
CPU_THRESHOLD=${4:-70}
MEMORY_THRESHOLD=${5:-80}
CHECK_INTERVAL=${6:-30}

echo "🚀 Iniciando Autoscaler para $SERVICE_NAME"
echo "   Min replicas: $MIN_REPLICAS"
echo "   Max replicas: $MAX_REPLICAS"
echo "   CPU threshold: $CPU_THRESHOLD%"
echo "   Memory threshold: $MEMORY_THRESHOLD%"
echo "   Check interval: ${CHECK_INTERVAL}s"

while true; do
    # Obter número atual de réplicas
    CURRENT_REPLICAS=$(docker service ls --filter name=$SERVICE_NAME --format "{{.Replicas}}" | cut -d'/' -f1)
    
    if [ -z "$CURRENT_REPLICAS" ]; then
        echo "❌ Serviço $SERVICE_NAME não encontrado"
        sleep $CHECK_INTERVAL
        continue
    fi
    
    # Obter estatísticas de containers
    STATS=$(docker stats --no-stream --format "{{.CPUPerc}},{{.MemPerc}}" $(docker ps --filter name=$SERVICE_NAME -q) 2>/dev/null)
    
    if [ -z "$STATS" ]; then
        echo "⚠️  Não foi possível obter estatísticas"
        sleep $CHECK_INTERVAL
        continue
    fi
    
    # Calcular média de CPU e memória
    AVG_CPU=0
    AVG_MEM=0
    COUNT=0
    
    while IFS=',' read -r cpu mem; do
        cpu_val=$(echo $cpu | sed 's/%//')
        mem_val=$(echo $mem | sed 's/%//')
        AVG_CPU=$(echo "$AVG_CPU + $cpu_val" | bc)
        AVG_MEM=$(echo "$AVG_MEM + $mem_val" | bc)
        COUNT=$((COUNT + 1))
    done <<< "$STATS"
    
    if [ $COUNT -gt 0 ]; then
        AVG_CPU=$(echo "scale=2; $AVG_CPU / $COUNT" | bc)
        AVG_MEM=$(echo "scale=2; $AVG_MEM / $COUNT" | bc)
        
        echo "📊 $(date '+%Y-%m-%d %H:%M:%S') - Replicas: $CURRENT_REPLICAS | CPU: ${AVG_CPU}% | MEM: ${AVG_MEM}%"
        
        # Decisão de scaling
        SHOULD_SCALE_UP=0
        SHOULD_SCALE_DOWN=0
        
        # Scale UP se CPU ou memória acima do threshold
        if (( $(echo "$AVG_CPU > $CPU_THRESHOLD" | bc -l) )) || (( $(echo "$AVG_MEM > $MEMORY_THRESHOLD" | bc -l) )); then
            if [ $CURRENT_REPLICAS -lt $MAX_REPLICAS ]; then
                SHOULD_SCALE_UP=1
            fi
        fi
        
        # Scale DOWN se CPU e memória abaixo de 30% do threshold
        LOW_CPU_THRESHOLD=$(echo "$CPU_THRESHOLD * 0.3" | bc)
        LOW_MEM_THRESHOLD=$(echo "$MEMORY_THRESHOLD * 0.3" | bc)
        
        if (( $(echo "$AVG_CPU < $LOW_CPU_THRESHOLD" | bc -l) )) && (( $(echo "$AVG_MEM < $LOW_MEM_THRESHOLD" | bc -l) )); then
            if [ $CURRENT_REPLICAS -gt $MIN_REPLICAS ]; then
                SHOULD_SCALE_DOWN=1
            fi
        fi
        
        # Executar scaling
        if [ $SHOULD_SCALE_UP -eq 1 ]; then
            NEW_REPLICAS=$((CURRENT_REPLICAS + 1))
            echo "🔼 SCALE UP: $CURRENT_REPLICAS -> $NEW_REPLICAS"
            docker service scale $SERVICE_NAME=$NEW_REPLICAS
        elif [ $SHOULD_SCALE_DOWN -eq 1 ]; then
            NEW_REPLICAS=$((CURRENT_REPLICAS - 1))
            echo "🔽 SCALE DOWN: $CURRENT_REPLICAS -> $NEW_REPLICAS"
            docker service scale $SERVICE_NAME=$NEW_REPLICAS
        fi
    fi
    
    sleep $CHECK_INTERVAL
done

