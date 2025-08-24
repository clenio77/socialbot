#!/usr/bin/env python3
"""
Script de teste completo do SocialBot
Execute: python test_system.py
"""

import sys
import asyncio
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from config.env_setup import get_system_status, is_system_ready
from monitoring.health_check import check_health, get_health_summary

async def test_system():
    """Testa o sistema completo."""
    print("🧪 SocialBot - Teste Completo do Sistema")
    print("=" * 50)
    
    # Teste 1: Configuração básica
    print("\n1️⃣ Testando configuração básica...")
    config_status = get_system_status()
    
    if config_status['ready']:
        print("✅ Configuração básica: OK")
    else:
        print("❌ Configuração básica: FALHOU")
        print("   Módulos com problemas:")
        for key, value in config_status.items():
            if key != 'config_summary' and not value:
                print(f"     - {key}")
        return False
    
    # Teste 2: Status de cada módulo
    print("\n2️⃣ Testando status dos módulos...")
    modules = ['telegram', 'ai', 'instagram', 'imgur']
    all_modules_ok = True
    
    for module in modules:
        if config_status[module]:
            print(f"   ✅ {module.upper()}: OK")
        else:
            print(f"   ❌ {module.upper()}: FALHOU")
            all_modules_ok = False
    
    if not all_modules_ok:
        print("   ⚠️  Alguns módulos não estão configurados")
        print("   O bot funcionará com funcionalidades limitadas")
    
    # Teste 3: Monitoramento de saúde
    print("\n3️⃣ Testando monitoramento de saúde...")
    try:
        health_status = await check_health()
        if health_status['overall_status'] == 'healthy':
            print("✅ Monitoramento de saúde: OK")
        else:
            print(f"⚠️  Monitoramento de saúde: {health_status['overall_status']}")
        
        # Exibe detalhes dos checks
        for check_name, check_data in health_status['checks'].items():
            status_icon = "✅" if check_data.get('status') == 'healthy' else "❌"
            print(f"   {status_icon} {check_name}: {check_data.get('status', 'unknown')}")
            
    except Exception as e:
        print(f"❌ Monitoramento de saúde: ERRO - {e}")
    
    # Teste 4: Resumo de saúde
    print("\n4️⃣ Resumo de saúde do sistema...")
    try:
        summary = get_health_summary()
        print(f"   Status geral: {summary['status']}")
        if 'uptime_percentage' in summary:
            print(f"   Uptime: {summary['uptime_percentage']}%")
        print(f"   Última verificação: {summary.get('last_check', 'N/A')}")
        
    except Exception as e:
        print(f"   ❌ Erro ao obter resumo: {e}")
    
    # Resultado final
    print("\n" + "=" * 50)
    if config_status['ready']:
        print("🎉 RESULTADO: SISTEMA PRONTO PARA EXECUÇÃO!")
        print("\n📱 Para iniciar o bot:")
        print("   python main.py")
        print("   # ou")
        print("   ./deploy.sh")
        print("   # ou")
        print("   ./deploy-docker.sh")
        return True
    else:
        print("❌ RESULTADO: SISTEMA NÃO CONFIGURADO!")
        print("\n🔧 Para configurar:")
        print("1. Crie arquivo .env com suas credenciais")
        print("2. Execute: python test_config.py")
        print("3. Corrija os problemas identificados")
        return False

def main():
    """Função principal."""
    try:
        result = asyncio.run(test_system())
        sys.exit(0 if result else 1)
    except KeyboardInterrupt:
        print("\n\n🛑 Teste interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Erro durante teste: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
