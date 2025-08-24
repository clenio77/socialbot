# 🔗 Conectando com GitHub e Deploy Automático

## 📋 **PASSO A PASSO COMPLETO:**

### **1. ✅ REPOSITÓRIO LOCAL CONFIGURADO:**
- ✅ Git inicializado
- ✅ Branch renomeada para `main`
- ✅ Arquivos adicionados
- ✅ Primeiro commit realizado

---

## 🚀 **PASSO 2: CONECTAR COM GITHUB**

### **2.1. Criar repositório no GitHub:**
1. Acesse: https://github.com
2. Clique em **"New repository"**
3. **Repository name:** `socialbot`
4. **Description:** `Bot de automação para Instagram com IA`
5. **Visibility:** `Public` ou `Private`
6. **NÃO** marque "Add a README file"
7. **NÃO** marque "Add .gitignore"
8. Clique em **"Create repository"**

### **2.2. Conectar repositório local:**
```bash
# Substitua SEU_USUARIO pelo seu username do GitHub
git remote add origin https://github.com/SEU_USUARIO/socialbot.git

# Verificar se foi adicionado
git remote -v
```

### **2.3. Fazer push para GitHub:**
```bash
# Primeiro push
git push -u origin main

# Verificar no GitHub se os arquivos apareceram
```

---

## 🔄 **PASSO 3: DEPLOY AUTOMÁTICO NO RENDER**

### **3.1. Acessar Render:**
1. Vá para: https://render.com
2. Clique em **"Sign Up"** ou **"Login"**
3. Faça login com sua conta GitHub

### **3.2. Criar Web Service:**
1. Clique em **"New +"**
2. Escolha **"Web Service"**
3. Conecte com seu repositório GitHub
4. Selecione o repositório **socialbot**

### **3.3. Configurar Serviço:**
- **Name:** `socialbot`
- **Environment:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python main.py`
- **Plan:** `Free` (750 horas/mês)

### **3.4. Configurar Variáveis de Ambiente:**
1. Clique em **"Environment"**
2. Adicione **TODAS** as variáveis do seu `.env`:

```bash
TELEGRAM_BOT_TOKEN=seu_token_aqui
GOOGLE_API_KEY=sua_chave_aqui
INSTAGRAM_APP_ID=seu_app_id_aqui
INSTAGRAM_APP_SECRET=seu_app_secret_aqui
ACCESS_TOKEN=seu_access_token_aqui
INSTAGRAM_ACCOUNT_ID=seu_account_id_aqui
IMGUR_CLIENT_ID=seu_client_id_aqui
LOG_LEVEL=INFO
API_TIMEOUT=30
MAX_RETRIES=3
PORT=8000
```

### **3.5. Configurar Health Check:**
- **Health Check Path:** `/health`
- **Auto-Deploy:** ✅ Ativado
- Clique em **"Create Web Service"**

---

## 🔧 **PASSO 4: CONFIGURAÇÃO AUTOMÁTICA**

### **4.1. O que acontece automaticamente:**
1. **Render detecta** mudanças no GitHub
2. **Build automático** com Python
3. **Deploy automático** da nova versão
4. **Bot reinicia** automaticamente

### **4.2. Para testar deploy automático:**
```bash
# Faça uma mudança qualquer
echo "# Teste" >> README.md

# Commit e push
git add README.md
git commit -m "🧪 Teste de deploy automático"
git push origin main

# Render fará deploy automático!
```

---

## 📱 **PASSO 5: TESTE DO BOT**

### **5.1. Verificar Status:**
- Acesse o domínio do Render
- Deve mostrar: "🤖 SocialBot - Status"

### **5.2. Verificar Saúde:**
- Acesse: `seu-dominio.onrender.com/health`
- Deve retornar JSON com status

### **5.3. Testar Bot:**
- No Telegram, envie `/start` para seu bot
- Bot deve responder normalmente

---

## 🚨 **SOLUÇÃO DE PROBLEMAS:**

### **❌ "Repository not found"**
**Solução:**
1. Verifique se o nome do repositório está correto
2. Confirme se você tem acesso ao repositório
3. Verifique se o repositório é público ou você tem permissão

### **❌ "Build failed"**
**Solução:**
1. Verifique se `requirements.txt` está correto
2. Confirme se todas as dependências estão listadas
3. Verifique logs de build no Render

### **❌ "Bot não responde"**
**Solução:**
1. Verifique variáveis de ambiente
2. Confirme se `TELEGRAM_BOT_TOKEN` está correto
3. Verifique logs de execução
4. **Aguarde 10-30 segundos** na primeira mensagem

---

## 🎯 **VERIFICAÇÃO FINAL:**

### **Checklist de sucesso:**
- [ ] Repositório criado no GitHub
- [ ] Repositório local conectado
- [ ] Primeiro push realizado
- [ ] Web Service criado no Render
- [ ] Variáveis de ambiente configuradas
- [ ] Deploy bem-sucedido
- [ ] Domínio funcionando
- [ ] Bot respondendo no Telegram
- [ ] Deploy automático funcionando

---

## 🎉 **PARABÉNS!**

Seu SocialBot está rodando com:
- ✅ **Repositório no GitHub** - Código versionado
- ✅ **Deploy automático** - A cada push
- ✅ **Render.com** - Plano gratuito ativo
- ✅ **Bot funcionando** - No Telegram
- ✅ **Zero custos** - Para começar

---

## 📞 **PRÓXIMOS PASSOS:**

### **Para desenvolvimento contínuo:**
1. **Faça mudanças** no código
2. **Commit e push** para GitHub
3. **Render faz deploy** automaticamente
4. **Bot atualiza** sem intervenção manual

### **Para monitoramento:**
1. **Verifique logs** no Render
2. **Monitore status** do bot
3. **Teste funcionalidades** regularmente

---

**🚀 Seu SocialBot está voando no GitHub + Render! 🎉**
