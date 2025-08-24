import logging
import requests
from io import BytesIO
from telegram import PhotoSize

from config.settings import IMGUR_CLIENT_ID

IS_IMGUR_CONFIGURED = bool(IMGUR_CLIENT_ID)
IMGUR_API_URL = "https://api.imgur.com/3/image"

async def _upload_to_imgur(image_bytes: bytes) -> str | None:
    """Faz o upload de bytes de uma imagem para o Imgur e retorna a URL."""
    if not IS_IMGUR_CONFIGURED:
        logging.warning("Upload para o Imgur desativado. Nenhuma chave de cliente foi fornecida.")
        return None

    headers = {"Authorization": f"Client-ID {IMGUR_CLIENT_ID}"}
    payload = {'image': image_bytes}

    try:
        logging.info("Fazendo upload da imagem para o Imgur...")
        response = requests.post(IMGUR_API_URL, headers=headers, files=payload)
        response.raise_for_status() # Lança um erro para respostas 4xx/5xx
        
        data = response.json()
        if data.get('success'):
            image_url = data['data']['link']
            logging.info(f"Upload para o Imgur bem-sucedido. URL: {image_url}")
            return image_url
        else:
            logging.error(f"Falha no upload para o Imgur: {data}")
            return None
    except requests.exceptions.RequestException as e:
        logging.error(f"Erro de rede ao contatar o Imgur: {e}")
        return None

async def get_public_url_from_photo(photo: PhotoSize) -> str | None:
    """Baixa uma foto do Telegram e faz o upload para o Imgur para obter uma URL pública."""
    logging.info("Baixando arquivo do Telegram...")
    try:
        with BytesIO() as file_stream:
            await photo.download_to_memory(out=file_stream)
            file_stream.seek(0)
            image_bytes = file_stream.read()
            
            # Agora faz o upload dos bytes para o Imgur
            return await _upload_to_imgur(image_bytes)

    except Exception as e:
        logging.error(f"Erro ao processar o arquivo do Telegram: {e}")
        return None
