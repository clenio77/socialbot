#!/usr/bin/env python3
"""
Script para testar configuração do SocialBot
Execute: python test_config.py
"""

import sys
import os
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from config.env_setup import get_system_status, is_system_ready

def main():
    """Testa configuração do sistema."""
    print("🔍 Testando configuração do SocialBot...")
    print("=" * 50)
    
    # Obtém status do sistema
    status = get_system_status()
    
    # Exibe status geral
    print(f"Status Geral: {'✅ PRONTO' if status['ready'] else '❌ NÃO CONFIGURADO'}")
    print()
    
    # Exibe status de cada módulo
    print("Status dos Módulos:")
    print(f"  Telegram: {'✅' if status['telegram'] else '❌'}")
    print(f"  IA (Gemini): {'✅' if status['ai'] else '❌'}")
    print(f"  Instagram: {'✅' if status['instagram'] else '❌'}")
    print(f"  Imgur: {'✅' if status['imgur'] else '❌'}")
    print()
    
    # Exibe configurações
    print("Configurações:")
    for key, value in status['config_summary'].items():
        status_icon = "✅" if value != "NÃO CONFIGURADO" else "❌"
        print(f"  {status_icon} {key}: {value}")
    
    print()
    
    # Recomendações
    if not status['ready']:
        print("❌ PROBLEMAS ENCONTRADOS:")
        print("Para resolver:")
        print("1. Crie um arquivo .env na raiz do projeto")
        print("2. Adicione as seguintes variáveis:")
        print()
        
        missing_modules = []
        if not status['telegram']:
            missing_modules.append("TELEGRAM_BOT_TOKEN")
        if not status['ai']:
            missing_modules.append("GOOGLE_API_KEY")
        if not status['instagram']:
            missing_modules.extend([
                "INSTAGRAM_APP_ID",
                "INSTAGRAM_APP_SECRET", 
                "ACCESS_TOKEN",
                "INSTAGRAM_ACCOUNT_ID"
            ])
        if not status['imgur']:
            missing_modules.append("IMGUR_CLIENT_ID")
        
        for var in missing_modules:
            print(f"   {var}=seu_valor_aqui")
        
        print()
        print("3. Reinicie o teste")
    else:
        print("✅ SISTEMA CONFIGURADO CORRETAMENTE!")
        print("O SocialBot está pronto para execução.")
        print("Execute: python main.py")

if __name__ == "__main__":
    main()
