import logging
import time
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.instagramuser import InstagramUser
from config.settings import (
    INSTAGRAM_APP_ID,
    INSTAGRAM_APP_SECRET,
    ACCESS_TOKEN,
    INSTAGRAM_ACCOUNT_ID,
)

IS_INSTAGRAM_CONFIGURED = all([
    INSTAGRAM_APP_ID,
    INSTAGRAM_APP_SECRET,
    ACCESS_TOKEN,
    INSTAGRAM_ACCOUNT_ID,
])

def initialize_api():
    if not IS_INSTAGRAM_CONFIGURED:
        logging.warning("A API do Instagram não está configurada. Impossível inicializar.")
        return False
    try:
        FacebookAdsApi.init(INSTAGRAM_APP_ID, INSTAGRAM_APP_SECRET, ACCESS_TOKEN)
        logging.info("API do Facebook/Instagram inicializada com sucesso.")
        return True
    except Exception as e:
        logging.error(f"Falha ao inicializar a API do Facebook/Instagram: {e}")
        return False

async def _create_media_container(image_url: str, caption: str):
    """Etapa 1: Cria um container de mídia no Instagram."""
    try:
        user = InstagramUser(fbid=INSTAGRAM_ACCOUNT_ID)
        params = {
            'image_url': image_url,
            'caption': caption,
        }
        container = user.create_media(params=params)
        return container.get('id')
    except Exception as e:
        logging.error(f"Erro ao criar o container de mídia: {e}")
        return None

async def _check_container_status(container_id: str):
    """Verifica o status do container até que esteja pronto ou falhe."""
    try:
        for _ in range(10): # Tenta por até 50 segundos
            status_request = FacebookAdsApi.get_instance().call(
                'GET',
                f'/{container_id}',
                params={'fields': 'status_code'}
            )
            status = status_request.json().get('status_code')
            logging.info(f"Status do container {container_id}: {status}")
            if status == 'FINISHED':
                return True
            if status == 'ERROR':
                logging.error(f"Criação do container {container_id} falhou.")
                return False
            time.sleep(5)
        logging.warning(f"Tempo de verificação do container {container_id} excedido.")
        return False
    except Exception as e:
        logging.error(f"Erro ao verificar status do container: {e}")
        return False

async def _publish_media_container(container_id: str):
    """Etapa 2: Publica um container de mídia já pronto."""
    try:
        user = InstagramUser(fbid=INSTAGRAM_ACCOUNT_ID)
        params = {
            'creation_id': container_id,
        }
        published_media = user.create_media_publish(params=params)
        return published_media.get('id')
    except Exception as e:
        logging.error(f"Erro ao publicar o container de mídia: {e}")
        return None

async def create_photo_post(image_url: str, caption: str):
    """Processo completo para criar um post com uma foto no Instagram."""
    if not IS_INSTAGRAM_CONFIGURED:
        return {"error": "API do Instagram não configurada."}

    logging.info("Iniciando processo de postagem no Instagram...")
    container_id = await _create_media_container(image_url, caption)

    if not container_id:
        return {"error": "Falha ao criar o container de mídia."}

    if not await _check_container_status(container_id):
        return {"error": "Container de mídia não ficou pronto a tempo ou falhou."}

    post_id = await _publish_media_container(container_id)

    if not post_id:
        return {"error": "Falha ao publicar o container de mídia."}

    logging.info(f"Postagem criada com sucesso! ID: {post_id}")
    return {"id": post_id}