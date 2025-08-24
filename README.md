# 🤖 SocialBot - Automação de Conteúdo para Instagram

O SocialBot é um assistente de automação para criadores de conteúdo que permite gerar legendas e hashtags com IA e postar automaticamente no Instagram através do Telegram.

## 🚀 Funcionalidades

- **📱 Interface via Telegram** - Fácil de usar em qualquer dispositivo
- **🤖 IA Generativa** - Gera legendas criativas e hashtags relevantes
- **📸 Postagem Automática** - Publica diretamente no Instagram
- **🔄 Fluxo Simplificado** - De mídia a publicação em menos de 1 minuto

## 📋 Pré-requisitos

- Python 3.10+
- Conta Instagram Business ou Creator
- Conta Google Cloud (para API Gemini)
- Conta Imgur (para upload de imagens)
- Bot do Telegram configurado

## ⚙️ Instalação

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd socialbot
```

### 2. Crie ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
# Telegram Bot
TELEGRAM_BOT_TOKEN=seu_token_aqui

# Google AI (Gemini)
GOOGLE_API_KEY=sua_chave_api_aqui

# Instagram Graph API
INSTAGRAM_APP_ID=seu_app_id_aqui
INSTAGRAM_APP_SECRET=seu_app_secret_aqui
ACCESS_TOKEN=seu_access_token_aqui
INSTAGRAM_ACCOUNT_ID=seu_account_id_aqui

# Imgur
IMGUR_CLIENT_ID=seu_client_id_aqui
```

## 🔑 Como obter as credenciais

### Telegram Bot Token
1. Acesse [@BotFather](https://t.me/BotFather) no Telegram
2. Use `/newbot` para criar um novo bot
3. Copie o token fornecido

### Google AI API Key
1. Acesse [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crie uma nova API key
3. Copie a chave gerada

### Instagram Graph API
1. Acesse [Facebook Developers](https://developers.facebook.com/)
2. Crie um novo app
3. Configure Instagram Basic Display
4. Obtenha as credenciais necessárias

### Imgur Client ID
1. Acesse [Imgur API](https://api.imgur.com/oauth2/addclient)
2. Registre uma nova aplicação
3. Copie o Client ID

## 🧪 Testando a configuração

Antes de executar o bot, teste se tudo está configurado:

```bash
python test_config.py
```

Este comando verificará todas as variáveis de ambiente e mostrará o status de cada módulo.

## 🚀 Executando o bot

```bash
python main.py
```

O bot iniciará e você verá logs indicando o status de cada módulo.

## 📱 Como usar

### 1. Inicie o bot
No Telegram, envie `/start` para o seu bot.

### 2. Crie uma nova publicação
Use `/newpost` para iniciar o processo.

### 3. Envie a mídia
Envie uma foto ou vídeo que deseja postar.

### 4. Descreva a ideia
Digite uma descrição do que você quer na legenda.

### 5. Aprove o conteúdo
O bot gerará 3 opções de legenda e hashtags. Aprove uma delas.

### 6. Publicação automática
O bot postará automaticamente no Instagram!

## 🏗️ Arquitetura

```
socialbot/
├── main.py                 # Ponto de entrada
├── bot/                    # Lógica do bot Telegram
│   ├── handlers.py        # Handlers de mensagens
│   └── conversations.py   # Gerenciamento de conversas
├── ai/                     # Serviços de IA
│   └── generator.py       # Geração de conteúdo com Gemini
├── instagram/              # Integração com Instagram
│   └── api.py             # API do Instagram Graph
├── media/                  # Processamento de mídia
│   └── uploader.py        # Upload para Imgur
└── config/                 # Configurações
    ├── settings.py        # Configurações do sistema
    └── env_setup.py       # Validação de ambiente
```

## 🔧 Desenvolvimento

### Estrutura de módulos
- **bot/**: Lógica de negócio do bot
- **ai/**: Integração com serviços de IA
- **instagram/**: API do Instagram
- **media/**: Processamento de arquivos
- **config/**: Configurações e validações

### Adicionando novas funcionalidades
1. Crie o módulo na pasta apropriada
2. Implemente a interface necessária
3. Adicione testes
4. Atualize a documentação

## 🐛 Solução de problemas

### Bot não inicia
- Verifique se todas as variáveis de ambiente estão configuradas
- Execute `python test_config.py` para diagnosticar
- Verifique os logs de erro

### Erro na API do Instagram
- Confirme se a conta é Business ou Creator
- Verifique se as credenciais estão corretas
- Confirme se o app está aprovado

### IA não gera conteúdo
- Verifique se a chave da Google AI está correta
- Confirme se há créditos disponíveis na conta

## 📊 Monitoramento

O bot inclui logging detalhado para monitoramento:
- Status de inicialização de cada módulo
- Logs de operações de usuário
- Erros e exceções
- Performance de APIs externas

## 🔒 Segurança

- **NUNCA** commite o arquivo `.env`
- Use variáveis de ambiente para credenciais
- Monitore logs para atividades suspeitas
- Mantenha as dependências atualizadas

## 📈 Roadmap

- [ ] Suporte a vídeos e Reels
- [ ] Stories automáticos
- [ ] Agendamento de publicações
- [ ] Analytics de performance
- [ ] Múltiplas contas Instagram
- [ ] Integração com outras redes sociais

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.

## 🆘 Suporte

Para suporte técnico ou dúvidas:
- Abra uma issue no GitHub
- Consulte a documentação
- Verifique os logs de erro

---

**Desenvolvido com ❤️ para criadores de conteúdo**
