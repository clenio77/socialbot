# 🔧 Guia Completo de Configuração - SocialBot

Este guia contém **TODAS** as instruções necessárias para configurar e fazer funcionar o SocialBot. Siga cada passo na ordem para garantir o sucesso.

## 📋 Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Preparação do Ambiente](#preparação-do-ambiente)
3. [Configuração do Telegram](#configuração-do-telegram)
4. [Configuração do Google AI](#configuração-do-google-ai)
5. [Configuração do Instagram](#configuração-do-instagram)
6. [Configuração do Imgur](#configuração-do-imgur)
7. [Arquivo .env Final](#arquivo-env-final)
8. [Teste da Configuração](#teste-da-configuração)
9. [Execução do Bot](#execução-do-bot)
10. [Primeiro Uso](#primeiro-uso)
11. [Solução de Problemas](#solução-de-problemas)
12. [Verificação Final](#verificação-final)

---

## 🎯 Pré-requisitos

### ✅ O que você precisa ter:
- [ ] Conta no Telegram
- [ ] Conta no Google (Gmail)
- [ ] Conta no Facebook
- [ ] Conta no Instagram (DEVE ser Business ou Creator)
- [ ] Conta no Imgur
- [ ] Python 3.10+ instalado
- [ ] Acesso à internet

### ⚠️ IMPORTANTE:
- **Instagram Business/Creator é OBRIGATÓRIO** - contas pessoais não funcionam
- **Todas as 7 credenciais são necessárias** para o bot funcionar
- **Reserve 30-60 minutos** para toda a configuração

---

## 🚀 Preparação do Ambiente

### 1. Clone o repositório (se ainda não fez)
```bash
git clone <url-do-repositorio>
cd socialbot
```

### 2. Crie ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```

### 4. Crie arquivo de configuração
```bash
cp .env.example .env
```

---

## 📱 Configuração do Telegram

### Passo 1: Acessar BotFather
1. Abra o Telegram
2. Procure por **@BotFather**
3. Clique em **Start** ou envie `/start`

### Passo 2: Criar novo bot
1. Envie o comando: `/newbot`
2. Digite um nome para o bot (ex: "Meu SocialBot")
3. Digite um username (deve terminar em 'bot', ex: "meu_socialbot_bot")

### Passo 3: Obter o token
1. BotFather enviará uma mensagem com o token
2. **COPIE O TOKEN COMPLETO** (ex: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)
3. Cole no arquivo `.env`:

```bash
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
```

### ✅ Verificação:
- [ ] Token copiado e colado no .env
- [ ] Token não tem espaços extras
- [ ] Token tem formato: `número:letras`

---

## 🤖 Configuração do Google AI (Gemini)

### Passo 1: Acessar Google AI Studio
1. Abra: https://makersuite.google.com/app/apikey
2. Faça login com sua conta Google
3. Aceite os termos de uso

### Passo 2: Criar API Key
1. Clique em **"Create API Key"**
2. Escolha **"Create API Key in existing project"**
3. Selecione um projeto (ou crie um novo)
4. Clique em **"Create API Key"**

### Passo 3: Copiar a chave
1. **COPIE A CHAVE COMPLETA** (ex: `AIzaSyC_1234567890abcdefghijklmnopqrstuvwxyz`)
2. Cole no arquivo `.env`:

```bash
GOOGLE_API_KEY=AIzaSyC_1234567890abcdefghijklmnopqrstuvwxyz
```

### ✅ Verificação:
- [ ] Chave copiada e colada no .env
- [ ] Chave começa com "AIza"
- [ ] Chave não tem espaços extras

---

## 📸 Configuração do Instagram

### ⚠️ PRÉ-REQUISITO CRÍTICO:
**Sua conta Instagram DEVE ser Business ou Creator!**

#### Como verificar:
1. Abra o Instagram
2. Vá em **Settings** → **Account**
3. Procure por **"Switch to Professional Account"**
4. Se não aparecer, sua conta já é Business/Creator

#### Como converter para Business:
1. Vá em **Settings** → **Account**
2. Clique em **"Switch to Professional Account"**
3. Escolha **"Business"** ou **"Creator"**
4. Siga os passos de configuração

---

### Passo 1: Criar App no Facebook
1. Acesse: https://developers.facebook.com/
2. Faça login com sua conta Facebook
3. Clique em **"My Apps"**
4. Clique em **"Create App"**
5. Escolha **"Consumer"** ou **"Business"**
6. Digite um nome para o app (ex: "SocialBot")
7. Digite seu email
8. Clique em **"Create App"**

### Passo 2: Obter App ID e App Secret
1. Na página do app, copie o **App ID** (ex: `123456789012345`)
2. Vá em **Settings** → **Basic**
3. Clique em **"Show"** no App Secret
4. Copie o **App Secret** (ex: `abcdef1234567890abcdef1234567890`)

### Passo 3: Adicionar Instagram Basic Display
1. No menu lateral, clique em **"Add Product"**
2. Procure por **"Instagram Basic Display"**
3. Clique em **"Set Up"**
4. Siga os passos de configuração

### Passo 4: Obter Access Token
1. No menu lateral, clique em **"Tools"** → **"Graph API Explorer"**
2. No dropdown, selecione seu app
3. Clique em **"Generate Access Token"**
4. Autorize as permissões solicitadas
5. **COPIE O TOKEN COMPLETO** (ex: `EAABwzLixnjYBO_1234567890abcdefghijklmnopqrstuvwxyz`)

### Passo 5: Obter Instagram Account ID
1. No Graph API Explorer, use o endpoint: `/me/accounts`
2. Clique em **"Submit"**
3. Procure pelo **Instagram Business Account**
4. **COPIE O ID** (ex: `17841412345678901`)

### Passo 6: Adicionar ao .env
```bash
INSTAGRAM_APP_ID=123456789012345
INSTAGRAM_APP_SECRET=abcdef1234567890abcdef1234567890
ACCESS_TOKEN=EAABwzLixnjYBO_1234567890abcdefghijklmnopqrstuvwxyz
INSTAGRAM_ACCOUNT_ID=17841412345678901
```

### ✅ Verificação:
- [ ] App ID copiado (apenas números)
- [ ] App Secret copiado (32 caracteres)
- [ ] Access Token copiado (começa com "EAAB")
- [ ] Instagram Account ID copiado (apenas números)
- [ ] Conta Instagram é Business/Creator

---

## 🖼️ Configuração do Imgur

### Passo 1: Acessar Imgur API
1. Abra: https://api.imgur.com/oauth2/addclient
2. Faça login no Imgur
3. Preencha os campos:

### Passo 2: Preencher formulário
- **Application name:** `SocialBot`
- **Authorization type:** `OAuth 2 authorization with a callback URL`
- **Authorization callback URL:** `http://localhost`
- **Application website:** `http://localhost`
- **Email:** `seu@email.com`
- **Description:** `Bot para automação de Instagram`

### Passo 3: Obter Client ID
1. Clique em **"Submit"**
2. **COPIE O CLIENT ID** (ex: `abcdef1234567890`)
3. Cole no arquivo `.env`:

```bash
IMGUR_CLIENT_ID=abcdef1234567890
```

### ✅ Verificação:
- [ ] Client ID copiado e colado no .env
- [ ] Client ID não tem espaços extras

---

## 📄 Arquivo .env Final

Seu arquivo `.env` deve ficar **EXATAMENTE** assim:

```bash
# Telegram Bot
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz

# Google AI (Gemini)
GOOGLE_API_KEY=AIzaSyC_1234567890abcdefghijklmnopqrstuvwxyz

# Instagram Graph API
INSTAGRAM_APP_ID=123456789012345
INSTAGRAM_APP_SECRET=abcdef1234567890abcdef1234567890
ACCESS_TOKEN=EAABwzLixnjYBO_1234567890abcdefghijklmnopqrstuvwxyz
INSTAGRAM_ACCOUNT_ID=17841412345678901

# Imgur
IMGUR_CLIENT_ID=abcdef1234567890

# Configurações opcionais
LOG_LEVEL=INFO
API_TIMEOUT=30
MAX_RETRIES=3
```

### ✅ Checklist final:
- [ ] Todas as 7 credenciais estão preenchidas
- [ ] Não há espaços extras antes ou depois dos valores
- [ ] Arquivo está salvo na raiz do projeto
- [ ] Nome do arquivo é exatamente `.env` (não `.env.txt`)

---

## 🧪 Teste da Configuração

### Passo 1: Executar teste básico
```bash
python3 test_config.py
```

### Resultado esperado:
```
🔍 Testando configuração do SocialBot...
==================================================
Status Geral: ✅ PRONTO

Status dos Módulos:
  Telegram: ✅
  IA (Gemini): ✅
  Instagram: ✅
  Imgur: ✅

Configurações:
  ✅ TELEGRAM_BOT_TOKEN: 1234567890:ABC...
  ✅ GOOGLE_API_KEY: AIzaSyC_1234...
  ✅ INSTAGRAM_APP_ID: 123456789012345
  ✅ INSTAGRAM_APP_SECRET: abcdef1234...
  ✅ ACCESS_TOKEN: EAABwzLixnjYBO_1234...
  ✅ INSTAGRAM_ACCOUNT_ID: 17841412345678901
  ✅ IMGUR_CLIENT_ID: abcdef1234567890

✅ SISTEMA CONFIGURADO CORRETAMENTE!
O SocialBot está pronto para execução.
Execute: python main.py
```

### ⚠️ Se der erro:
- Verifique se todas as credenciais estão corretas
- Confirme se a conta Instagram é Business/Creator
- Verifique se não há espaços extras no .env

---

## 🚀 Execução do Bot

### Opção 1: Deploy local (Recomendado)
```bash
./deploy.sh
```

### Opção 2: Deploy com Docker
```bash
./deploy-docker.sh
```

### Opção 3: Execução manual
```bash
python3 main.py
```

### ✅ Verificação de execução:
- [ ] Bot inicia sem erros
- [ ] Logs mostram "✅ Sistema configurado e pronto para execução!"
- [ ] Logs mostram "🎉 Bot configurado e iniciando..."
- [ ] Bot responde "Bot em execução..."

---

## 📱 Primeiro Uso

### Passo 1: Iniciar conversa
1. No Telegram, procure pelo seu bot
2. Clique em **Start** ou envie `/start`
3. Bot deve responder com mensagem de boas-vindas

### Passo 2: Criar primeira publicação
1. Envie `/newpost`
2. Bot pedirá para enviar uma foto/vídeo
3. Envie uma imagem de teste

### Passo 3: Descrever ideia
1. Bot pedirá uma descrição
2. Digite algo simples como: "Post sobre tecnologia"

### Passo 4: Aprovar conteúdo
1. Bot gerará 3 opções de legenda + hashtags
2. Aprove uma das opções

### Passo 5: Postagem automática
1. Bot tentará postar no Instagram
2. Se der certo, você verá confirmação
3. Verifique no Instagram se a postagem apareceu

---

## 🚨 Solução de Problemas

### ❌ "Instagram API não configurada"
**Problema:** Credenciais do Instagram incorretas
**Solução:**
1. Verifique se todas as 4 credenciais do Instagram estão corretas
2. Confirme se a conta Instagram é Business/Creator
3. Verifique se o Access Token não expirou

### ❌ "Google API não configurada"
**Problema:** Chave da Google AI incorreta
**Solução:**
1. Verifique se a GOOGLE_API_KEY está correta
2. Confirme se a API está ativa em https://makersuite.google.com/app/apikey
3. Verifique se não há espaços extras

### ❌ "Telegram Bot não responde"
**Problema:** Token do bot incorreto
**Solução:**
1. Verifique se o TELEGRAM_BOT_TOKEN está correto
2. Teste enviando `/start` para @BotFather
3. Confirme se o bot está ativo

### ❌ "Imgur upload falha"
**Problema:** Client ID do Imgur incorreto
**Solução:**
1. Verifique se o IMGUR_CLIENT_ID está correto
2. Confirme se o app está aprovado no Imgur
3. Verifique se não há espaços extras

### ❌ "Container de mídia falhou"
**Problema:** Instagram API com erro
**Solução:**
1. Verifique se a conta Instagram é Business/Creator
2. Confirme se o app Facebook está aprovado
3. Verifique se as permissões estão corretas

---

## ✅ Verificação Final

### Checklist de sucesso:
- [ ] `python3 test_config.py` retorna "✅ PRONTO"
- [ ] Bot inicia sem erros
- [ ] Bot responde a `/start` no Telegram
- [ ] Bot aceita `/newpost` e recebe mídia
- [ ] IA gera legendas e hashtags
- [ ] Postagem no Instagram funciona
- [ ] Logs mostram sucesso em todas as operações

### Comando de teste final:
```bash
python3 test_system.py
```

**Resultado esperado:**
```
🎉 RESULTADO: SISTEMA PRONTO PARA EXECUÇÃO!

📱 Para iniciar o bot:
   python main.py
   # ou
   ./deploy.sh
   # ou
   ./deploy-docker.sh
```

---

## 🎯 Resumo Rápido

```bash
# 1. Configure credenciais (30-60 min)
cp .env.example .env
# Edite .env com suas 7 credenciais

# 2. Teste configuração (2 min)
python3 test_config.py

# 3. Execute o bot (1 min)
./deploy.sh

# 4. Teste no Telegram
# Envie /start para seu bot
```

---

## 📞 Suporte

### Se algo não funcionar:
1. **Execute:** `python3 test_config.py`
2. **Verifique:** Logs de erro
3. **Confirme:** Todas as credenciais estão corretas
4. **Teste:** Cada API individualmente
5. **Abra issue:** No GitHub com logs de erro

### Links úteis:
- [Telegram BotFather](https://t.me/BotFather)
- [Google AI Studio](https://makersuite.google.com/app/apikey)
- [Facebook Developers](https://developers.facebook.com/)
- [Imgur API](https://api.imgur.com/oauth2/addclient)

---

## 🎉 Parabéns!

Se você chegou até aqui e tudo está funcionando, **PARABÉNS!** 🎉

Você configurou com sucesso um sistema de automação de conteúdo para Instagram que:
- ✅ Gera legendas criativas com IA
- ✅ Cria hashtags otimizadas
- ✅ Posta automaticamente no Instagram
- ✅ Economiza 30-45 minutos por publicação
- ✅ Funciona via Telegram (qualquer dispositivo)

**Agora é só usar e aproveitar!** 🚀

---

**📝 Mantenha este arquivo para referência futura e para ajudar outros usuários!**
