import os
from dotenv import load_dotenv
import logging

# Configuração básica de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# --- Telegram Configuration ---
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TELEGRAM_BOT_TOKEN:
    logging.error("Erro: A variável de ambiente TELEGRAM_BOT_TOKEN não foi definida.")
    raise ValueError("O token do bot do Telegram não foi encontrado. Configure-o no arquivo .env.")

# --- Google AI Configuration ---
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    logging.warning("Aviso: A variável de ambiente GOOGLE_API_KEY não foi definida. Funções de IA não funcionarão.")

# --- Instagram API Configuration ---
INSTAGRAM_APP_ID = os.getenv("INSTAGRAM_APP_ID")
INSTAGRAM_APP_SECRET = os.getenv("INSTAGRAM_APP_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
INSTAGRAM_ACCOUNT_ID = os.getenv("INSTAGRAM_ACCOUNT_ID")

if not all([INSTAGRAM_APP_ID, INSTAGRAM_APP_SECRET, ACCESS_TOKEN, INSTAGRAM_ACCOUNT_ID]):
    logging.warning("Aviso: As credenciais da API do Instagram não estão completamente configuradas. A postagem no Instagram não funcionará.")

# --- Imgur API Configuration ---
IMGUR_CLIENT_ID = os.getenv("IMGUR_CLIENT_ID")
if not IMGUR_CLIENT_ID:
    logging.warning("Aviso: O IMGUR_CLIENT_ID não foi configurado. O upload de imagens não funcionará.")
