from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from ai.generator import generate_text_from_prompt, IS_AI_CONFIGURED
from instagram.api import create_photo_post, IS_INSTAGRAM_CONFIGURED
from media.uploader import get_public_url_from_photo, IS_IMGUR_CONFIGURED
import logging

# Estados da conversa
AWAITING_MEDIA, AWAITING_PROMPT = range(2)

# --- Handlers de Conversa ---

async def new_post(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Inicia a conversa para criar um novo post."""
    await update.message.reply_text(
        "Ótimo! Por favor, envie a foto ou vídeo que você quer postar."
    )
    return AWAITING_MEDIA

async def media_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Recebe a foto, faz o upload para o Imgur e pede o prompt."""
    photo = update.message.photo[-1] if update.message.photo else None
    if not photo:
        await update.message.reply_text("Por favor, envie uma foto.")
        return AWAITING_MEDIA

    await update.message.reply_text("Foto recebida. Fazendo upload para obter uma URL pública...")

    if not IS_IMGUR_CONFIGURED:
        await update.message.reply_text("Upload de imagem desativado. Por favor, configure a chave do Imgur.")
        context.user_data.clear()
        return ConversationHandler.END

    public_url = await get_public_url_from_photo(photo)

    if not public_url:
        await update.message.reply_text("Desculpe, não consegui fazer o upload da sua imagem. Tente novamente mais tarde.")
        context.user_data.clear()
        return ConversationHandler.END

    context.user_data['public_url'] = public_url
    await update.message.reply_text(
        f"Upload completo! Agora, me diga qual é a ideia para a legenda e hashtags."
    )
    return AWAITING_PROMPT

async def prompt_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Recebe o prompt, gera o conteúdo e posta no Instagram usando a URL pública."""
    prompt = update.message.text
    public_url = context.user_data.get('public_url')

    if not public_url:
        await update.message.reply_text("Ocorreu um erro, não encontrei a URL da imagem. Vamos tentar de novo. Use /newpost")
        return ConversationHandler.END

    logging.info(f"Prompt recebido para a URL {public_url}: {prompt}")
    await update.message.reply_text("Entendi! Gerando ideias com a IA... 🤖")

    ai_response = "Legenda gerada pela IA."
    if IS_AI_CONFIGURED:
        final_prompt = f"Crie uma legenda e hashtags para uma foto. A ideia do post é: '{prompt}'. Gere 3 opções de legenda e um bloco de hashtags relevantes."
        ai_response = await generate_text_from_prompt(final_prompt)
        await update.message.reply_text(f"Aqui estão algumas ideias:\n\n{ai_response}")
    else:
        await update.message.reply_text("A IA não está configurada, usando legenda padrão.")

    await update.message.reply_text("Agora, tentando postar no Instagram...")
    if IS_INSTAGRAM_CONFIGURED:
        caption = ai_response.split('\n')[0]
        post_result = await create_photo_post(image_url=public_url, caption=caption)
        
        if "error" in post_result:
            await update.message.reply_text(f"Falha ao postar no Instagram: {post_result['error']}")
        else:
            await update.message.reply_text(f"Postagem no Instagram criada com sucesso! ID: {post_result['id']}")
    else:
        await update.message.reply_text("A postagem no Instagram está desativada pois as credenciais não foram configuradas.")

    context.user_data.clear()
    await update.message.reply_text("Processo finalizado! Para criar um novo post, use o comando /newpost.")
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancela a operação atual."""
    context.user_data.clear()
    await update.message.reply_text("Operação cancelada.")
    return ConversationHandler.END

# --- Handlers Comuns ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Envia uma mensagem de boas-vindas."""
    user = update.effective_user
    await update.message.reply_html(
        f"Olá, {user.mention_html()}!\n\n"
        f"Eu sou o SocialBot. Use o comando /newpost para começar a criar uma publicação."
    )