import logging
import google.generativeai as genai
from config.settings import GOOGLE_API_KEY

# Flag para verificar se a IA está funcional
IS_AI_CONFIGURED = False

# Configura a API do Google Gemini
if GOOGLE_API_KEY:
    try:
        genai.configure(api_key=GOOGLE_API_KEY)
        IS_AI_CONFIGURED = True
        logging.info("API do Google Gemini configurada com sucesso.")
    except Exception as e:
        logging.error(f"Falha ao configurar a API do Gemini: {e}")
else:
    logging.warning("A chave da API do Google não foi encontrada. O módulo de IA está desativado.")

def get_generative_model():
    """Retorna uma instância do modelo generativo."""
    if not IS_AI_CONFIGURED:
        return None
    # Usando um modelo mais recente e eficiente
    return genai.GenerativeModel('gemini-1.5-flash')

async def generate_text_from_prompt(prompt: str) -> str:
    """Gera conteúdo de texto a partir de um prompt usando o Gemini.

    Args:
        prompt: O texto de entrada para a IA.

    Returns:
        O texto gerado pela IA ou uma mensagem de erro.
    """
    model = get_generative_model()
    if not model:
        return "Desculpe, a função de IA não está configurada corretamente."

    try:
        # Geração de conteúdo de forma assíncrona
        response = await model.generate_content_async(prompt)
        return response.text
    except Exception as e:
        logging.error(f"Erro ao gerar conteúdo com a API do Gemini: {e}")
        return f"Ocorreu um erro ao contatar a IA. Tente novamente mais tarde."

# Futuramente, podemos adicionar uma função para análise de imagem:
# async def generate_text_from_image_and_prompt(image_data, prompt: str) -> str:
#     pass
