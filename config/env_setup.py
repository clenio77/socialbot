"""
Módulo para configuração e validação de ambiente
"""
import os
import logging
from typing import Dict, List, Optional

class EnvironmentConfig:
    """Classe para gerenciar configurações de ambiente."""
    
    def __init__(self):
        self.required_vars = [
            'TELEGRAM_BOT_TOKEN',
            'GOOGLE_API_KEY', 
            'INSTAGRAM_APP_ID',
            'INSTAGRAM_APP_SECRET',
            'ACCESS_TOKEN',
            'INSTAGRAM_ACCOUNT_ID',
            'IMGUR_CLIENT_ID'
        ]
        
        self.optional_vars = [
            'LOG_LEVEL',
            'API_TIMEOUT',
            'MAX_RETRIES'
        ]
        
        self.config = {}
        self.load_environment()
    
    def load_environment(self) -> None:
        """Carrega variáveis de ambiente."""
        for var in self.required_vars + self.optional_vars:
            value = os.getenv(var)
            if value:
                self.config[var] = value
            elif var in self.required_vars:
                logging.warning(f"Variável de ambiente obrigatória não encontrada: {var}")
    
    def get(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """Obtém valor de configuração."""
        return self.config.get(key, default)
    
    def is_configured(self) -> bool:
        """Verifica se todas as variáveis obrigatórias estão configuradas."""
        missing_vars = [var for var in self.required_vars if var not in self.config]
        if missing_vars:
            logging.error(f"Variáveis de ambiente faltando: {missing_vars}")
            return False
        return True
    
    def get_config_summary(self) -> Dict[str, str]:
        """Retorna resumo da configuração (sem valores sensíveis)."""
        summary = {}
        for var in self.required_vars + self.optional_vars:
            if var in self.config:
                # Mascara valores sensíveis
                if 'TOKEN' in var or 'SECRET' in var or 'KEY' in var:
                    summary[var] = f"{self.config[var][:8]}..." if len(self.config[var]) > 8 else "***"
                else:
                    summary[var] = self.config[var]
            else:
                summary[var] = "NÃO CONFIGURADO"
        return summary
    
    def validate_instagram_config(self) -> bool:
        """Valida configuração específica do Instagram."""
        instagram_vars = [
            'INSTAGRAM_APP_ID',
            'INSTAGRAM_APP_SECRET', 
            'ACCESS_TOKEN',
            'INSTAGRAM_ACCOUNT_ID'
        ]
        return all(var in self.config for var in instagram_vars)
    
    def validate_ai_config(self) -> bool:
        """Valida configuração da IA."""
        return 'GOOGLE_API_KEY' in self.config
    
    def validate_telegram_config(self) -> bool:
        """Valida configuração do Telegram."""
        return 'TELEGRAM_BOT_TOKEN' in self.config
    
    def validate_imgur_config(self) -> bool:
        """Valida configuração do Imgur."""
        return 'IMGUR_CLIENT_ID' in self.config

# Instância global
env_config = EnvironmentConfig()

def get_env_config() -> EnvironmentConfig:
    """Retorna instância global da configuração."""
    return env_config

def is_system_ready() -> bool:
    """Verifica se o sistema está pronto para execução."""
    return env_config.is_configured()

def get_system_status() -> Dict[str, any]:
    """Retorna status completo do sistema."""
    return {
        'ready': is_system_ready(),
        'telegram': env_config.validate_telegram_config(),
        'ai': env_config.validate_ai_config(),
        'instagram': env_config.validate_instagram_config(),
        'imgur': env_config.validate_imgur_config(),
        'config_summary': env_config.get_config_summary()
    }
