"""
Módulo de monitoramento de saúde do SocialBot
"""
import asyncio
import logging
import time
from typing import Dict, List, Optional
from datetime import datetime, timedelta

from config.env_setup import get_system_status
from instagram.api import IS_INSTAGRAM_CONFIGURED
from ai.generator import IS_AI_CONFIGURED
from media.uploader import IS_IMGUR_CONFIGURED

class HealthMonitor:
    """Monitor de saúde do sistema."""
    
    def __init__(self):
        self.health_history = []
        self.last_check = None
        self.check_interval = 300  # 5 minutos
        
    async def check_system_health(self) -> Dict:
        """Verifica saúde geral do sistema."""
        start_time = time.time()
        
        health_status = {
            'timestamp': datetime.now().isoformat(),
            'overall_status': 'healthy',
            'checks': {},
            'response_time': 0,
            'errors': []
        }
        
        try:
            # Verifica configuração básica
            config_status = get_system_status()
            health_status['checks']['configuration'] = {
                'status': 'healthy' if config_status['ready'] else 'unhealthy',
                'details': config_status
            }
            
            # Verifica APIs externas
            api_checks = await self._check_external_apis()
            health_status['checks']['external_apis'] = api_checks
            
            # Verifica recursos do sistema
            system_checks = self._check_system_resources()
            health_status['checks']['system_resources'] = system_checks
            
            # Determina status geral
            all_healthy = all(
                check.get('status') == 'healthy' 
                for check in health_status['checks'].values()
            )
            
            health_status['overall_status'] = 'healthy' if all_healthy else 'degraded'
            
        except Exception as e:
            health_status['overall_status'] = 'unhealthy'
            health_status['errors'].append(str(e))
            logging.error(f"Erro durante verificação de saúde: {e}")
        
        finally:
            health_status['response_time'] = time.time() - start_time
            self.health_history.append(health_status)
            self.last_check = datetime.now()
            
            # Mantém apenas últimas 100 verificações
            if len(self.health_history) > 100:
                self.health_history = self.health_history[-100:]
        
        return health_status
    
    async def _check_external_apis(self) -> Dict:
        """Verifica APIs externas."""
        checks = {}
        
        # Verifica Instagram API
        if IS_INSTAGRAM_CONFIGURED:
            checks['instagram'] = {
                'status': 'healthy',
                'configured': True,
                'last_check': datetime.now().isoformat()
            }
        else:
            checks['instagram'] = {
                'status': 'unhealthy',
                'configured': False,
                'error': 'API não configurada'
            }
        
        # Verifica Google AI API
        if IS_AI_CONFIGURED:
            checks['google_ai'] = {
                'status': 'healthy',
                'configured': True,
                'last_check': datetime.now().isoformat()
            }
        else:
            checks['google_ai'] = {
                'status': 'unhealthy',
                'configured': False,
                'error': 'API não configurada'
            }
        
        # Verifica Imgur API
        if IS_IMGUR_CONFIGURED:
            checks['imgur'] = {
                'status': 'healthy',
                'configured': True,
                'last_check': datetime.now().isoformat()
            }
        else:
            checks['imgur'] = {
                'status': 'unhealthy',
                'configured': False,
                'error': 'API não configurada'
            }
        
        return checks
    
    def _check_system_resources(self) -> Dict:
        """Verifica recursos do sistema."""
        import psutil
        
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            checks = {
                'cpu': {
                    'status': 'healthy' if cpu_percent < 80 else 'warning',
                    'usage_percent': cpu_percent,
                    'threshold': 80
                },
                'memory': {
                    'status': 'healthy' if memory.percent < 80 else 'warning',
                    'usage_percent': memory.percent,
                    'available_gb': round(memory.available / (1024**3), 2),
                    'threshold': 80
                },
                'disk': {
                    'status': 'healthy' if disk.percent < 90 else 'warning',
                    'usage_percent': disk.percent,
                    'free_gb': round(disk.free / (1024**3), 2),
                    'threshold': 90
                }
            }
            
            return checks
            
        except ImportError:
            return {
                'status': 'unknown',
                'error': 'psutil não disponível para monitoramento de recursos'
            }
    
    def get_health_summary(self) -> Dict:
        """Retorna resumo da saúde do sistema."""
        if not self.health_history:
            return {'status': 'unknown', 'message': 'Nenhuma verificação realizada'}
        
        recent_checks = [
            check for check in self.health_history 
            if datetime.fromisoformat(check['timestamp']) > datetime.now() - timedelta(hours=1)
        ]
        
        if not recent_checks:
            return {'status': 'unknown', 'message': 'Verificações muito antigas'}
        
        healthy_count = sum(1 for check in recent_checks if check['overall_status'] == 'healthy')
        total_count = len(recent_checks)
        uptime_percentage = (healthy_count / total_count) * 100
        
        return {
            'status': 'healthy' if uptime_percentage >= 95 else 'degraded',
            'uptime_percentage': round(uptime_percentage, 2),
            'total_checks': total_count,
            'healthy_checks': healthy_count,
            'last_check': self.last_check.isoformat() if self.last_check else None
        }
    
    def get_health_history(self, hours: int = 24) -> List[Dict]:
        """Retorna histórico de saúde das últimas N horas."""
        cutoff_time = datetime.now() - timedelta(hours=hours)
        return [
            check for check in self.health_history
            if datetime.fromisoformat(check['timestamp']) > cutoff_time
        ]

# Instância global
health_monitor = HealthMonitor()

async def check_health() -> Dict:
    """Função de conveniência para verificar saúde."""
    return await health_monitor.check_system_health()

def get_health_summary() -> Dict:
    """Função de conveniência para obter resumo de saúde."""
    return health_monitor.get_health_summary()
