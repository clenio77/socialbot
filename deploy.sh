#!/bin/bash

# SocialBot - Script de Deploy
# Execute: ./deploy.sh

set -e  # Para em caso de erro

echo "🚀 SocialBot - Script de Deploy"
echo "================================"

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Instale Python 3.10+ primeiro."
    exit 1
fi

# Verifica versão do Python
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.10"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ Python $REQUIRED_VERSION+ é necessário. Versão atual: $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION encontrado"

# Verifica se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativa o ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Instala/atualiza dependências
echo "📥 Instalando dependências..."
pip install --upgrade pip
pip install -r requirements.txt

# Verifica configuração
echo "🔍 Verificando configuração..."
if [ ! -f ".env" ]; then
    echo "⚠️  Arquivo .env não encontrado!"
    echo "📝 Crie o arquivo .env com suas credenciais:"
    echo "   cp .env.example .env"
    echo "   # Edite .env com suas credenciais reais"
    echo ""
    echo "❌ Deploy cancelado. Configure o .env primeiro."
    exit 1
fi

# Testa configuração
echo "🧪 Testando configuração..."
python test_config.py

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Configuração válida!"
    echo ""
    echo "🚀 Iniciando SocialBot..."
    echo "📱 Use Ctrl+C para parar o bot"
    echo ""
    
    # Inicia o bot
    python main.py
else
    echo ""
    echo "❌ Configuração inválida!"
    echo "🔧 Corrija os problemas e tente novamente."
    exit 1
fi
