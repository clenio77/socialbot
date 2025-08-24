#!/usr/bin/env python3
"""
Endpoint de saúde para Railway.app
"""
from flask import Flask, jsonify
from config.env_setup import get_system_status
import os

app = Flask(__name__)

@app.route('/')
def home():
    """Página inicial."""
    return """
    <h1>🤖 SocialBot - Status</h1>
    <p>Bot está rodando no Railway!</p>
    <p><a href="/health">Verificar saúde do sistema</a></p>
    """

@app.route('/health')
def health():
    """Endpoint de saúde do sistema."""
    try:
        status = get_system_status()
        return jsonify({
            "status": "healthy" if status['ready'] else "unhealthy",
            "timestamp": status.get('timestamp', 'N/A'),
            "modules": {
                "telegram": status['telegram'],
                "ai": status['ai'],
                "instagram": status['instagram'],
                "imgur": status['imgur']
            },
            "message": "SocialBot está funcionando no Railway!"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "message": "Erro ao verificar saúde do sistema"
        }), 500

@app.route('/status')
def status():
    """Status detalhado do sistema."""
    try:
        status = get_system_status()
        return jsonify(status)
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)
