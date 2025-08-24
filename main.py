import logging
from telegram.ext import (
    Application,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    filters,
)

# Importa as configurações e todos os handlers necessários
from config.settings import TELEGRAM_BOT_TOKEN
from config.env_setup import is_system_ready, get_system_status
from bot.handlers import (
    start,
    new_post,
    media_handler,
    prompt_handler,
    cancel,
    AWAITING_MEDIA,
    AWAITING_PROMPT,
)
from instagram.api import initialize_api as initialize_instagram_api

# Configuração do logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

def check_system_requirements() -> bool:
    """Verifica se o sistema está pronto para execução."""
    if not is_system_ready():
        logger.error("❌ Sistema não está configurado corretamente!")
        status = get_system_status()
        logger.error("Status do sistema:")
        for key, value in status.items():
            if key != 'config_summary':
                logger.error(f"  {key}: {'✅' if value else '❌'}")
        
        logger.error("Configurações:")
        for key, value in status['config_summary'].items():
            logger.error(f"  {key}: {value}")
        
        logger.error("\nPara configurar o sistema:")
        logger.error("1. Copie .env.example para .env")
        logger.error("2. Preencha todas as variáveis obrigatórias")
        logger.error("3. Reinicie o bot")
        return False
    
    logger.info("✅ Sistema configurado e pronto para execução!")
    return True

def main() -> None:
    """Inicia o bot e configura os handlers."""
    logger.info("🚀 Iniciando SocialBot...")
    
    # Verifica configuração do sistema
    if not check_system_requirements():
        logger.error("❌ Falha na verificação de requisitos. Bot não iniciado.")
        return

    if not TELEGRAM_BOT_TOKEN:
        logger.error("Token do Telegram não encontrado. Verifique seu .env.")
        return

    # Inicializa a API do Instagram
    logger.info("🔗 Inicializando API do Instagram...")
    if initialize_instagram_api():
        logger.info("✅ API do Instagram inicializada com sucesso!")
    else:
        logger.warning("⚠️ API do Instagram não pôde ser inicializada.")

    # Cria aplicação do Telegram
    logger.info("🤖 Configurando bot do Telegram...")
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # --- Configuração do ConversationHandler para o fluxo de postagem ---
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("newpost", new_post)],
        states={
            AWAITING_MEDIA: [
                MessageHandler(filters.PHOTO, media_handler)
                # Adicionar filters.VIDEO aqui no futuro
            ],
            AWAITING_PROMPT: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, prompt_handler)
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    # Adiciona os handlers à aplicação
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("start", start)) # O /start continua independente

    logger.info("🎉 Bot configurado e iniciando...")
    logger.info("📱 Use /start para começar a usar o bot")
    logger.info("📝 Use /newpost para criar uma nova publicação")
    
    try:
        application.run_polling()
    except KeyboardInterrupt:
        logger.info("🛑 Bot interrompido pelo usuário")
    except Exception as e:
        logger.error(f"❌ Erro fatal no bot: {e}")
        raise

if __name__ == "__main__":
    main()