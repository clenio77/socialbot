#!/bin/bash

# SocialBot - Script de Deploy com Docker
# Execute: ./deploy-docker.sh

set -e  # Para em caso de erro

echo "🐳 SocialBot - Deploy com Docker"
echo "================================="

# Verifica se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Docker não encontrado. Instale o Docker primeiro."
    exit 1
fi

# Verifica se Docker Compose está disponível
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose não encontrado. Instale o Docker Compose primeiro."
    exit 1
fi

echo "✅ Docker encontrado: $(docker --version)"
echo "✅ Docker Compose encontrado: $(docker-compose --version)"

# Verifica se o arquivo .env existe
if [ ! -f ".env" ]; then
    echo "⚠️  Arquivo .env não encontrado!"
    echo "📝 Crie o arquivo .env com suas credenciais:"
    echo "   cp .env.example .env"
    echo "   # Edite .env com suas credenciais reais"
    echo ""
    echo "❌ Deploy cancelado. Configure o .env primeiro."
    exit 1
fi

# Para containers existentes
echo "🛑 Parando containers existentes..."
docker-compose down 2>/dev/null || true

# Remove imagens antigas
echo "🧹 Removendo imagens antigas..."
docker-compose down --rmi all 2>/dev/null || true

# Constrói nova imagem
echo "🔨 Construindo nova imagem..."
docker-compose build --no-cache

# Inicia o serviço
echo "🚀 Iniciando SocialBot..."
docker-compose up -d

# Aguarda inicialização
echo "⏳ Aguardando inicialização..."
sleep 10

# Verifica status
echo "🔍 Verificando status..."
docker-compose ps

# Mostra logs
echo "📋 Últimos logs:"
docker-compose logs --tail=20

echo ""
echo "✅ SocialBot deployado com sucesso!"
echo "📱 O bot está rodando em background"
echo ""
echo "📋 Comandos úteis:"
echo "   docker-compose logs -f    # Ver logs em tempo real"
echo "   docker-compose down       # Parar o bot"
echo "   docker-compose restart    # Reiniciar o bot"
echo "   docker-compose ps         # Ver status"
