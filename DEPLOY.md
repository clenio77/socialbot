# 🚀 Guia de Deploy - SocialBot

Este guia explica como fazer o deploy do SocialBot em diferentes ambientes.

## 📋 Pré-requisitos

- Python 3.10+
- Docker (opcional)
- Contas e credenciais das APIs necessárias

## 🔧 Deploy Local (Recomendado para desenvolvimento)

### 1. Configuração do ambiente
```bash
# Clone o repositório
git clone <url-do-repositorio>
cd socialbot

# Crie ambiente virtual
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instale dependências
pip install -r requirements.txt
```

### 2. Configuração das credenciais
```bash
# Crie arquivo .env
cp .env.example .env

# Edite .env com suas credenciais reais
nano .env  # ou use seu editor preferido
```

### 3. Teste da configuração
```bash
# Teste básico
python3 test_config.py

# Teste completo do sistema
python3 test_system.py
```

### 4. Execução
```bash
# Inicie o bot
python3 main.py

# Ou use o script de deploy
./deploy.sh
```

## 🐳 Deploy com Docker

### 1. Construir e executar
```bash
# Construir imagem
docker build -t socialbot .

# Executar container
docker run -d --name socialbot --env-file .env socialbot

# Ou usar docker-compose
docker-compose up -d
```

### 2. Script automatizado
```bash
# Use o script de deploy Docker
./deploy-docker.sh
```

## ☁️ Deploy em Nuvem

### Google Cloud Run
```bash
# Construir e fazer push da imagem
gcloud builds submit --tag gcr.io/PROJECT_ID/socialbot

# Deploy no Cloud Run
gcloud run deploy socialbot \
  --image gcr.io/PROJECT_ID/socialbot \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### AWS ECS
```bash
# Construir e fazer push da imagem
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

docker build -t socialbot .
docker tag socialbot:latest ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/socialbot:latest
docker push ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/socialbot:latest
```

### Heroku
```bash
# Login no Heroku
heroku login

# Criar app
heroku create socialbot-app

# Configurar variáveis de ambiente
heroku config:set TELEGRAM_BOT_TOKEN=seu_token
heroku config:set GOOGLE_API_KEY=sua_chave
# ... outras variáveis

# Deploy
git push heroku main
```

## 🔍 Verificação do Deploy

### 1. Logs do sistema
```bash
# Logs em tempo real
docker-compose logs -f

# Logs específicos
docker logs socialbot
```

### 2. Status de saúde
```bash
# Teste de configuração
python3 test_config.py

# Teste completo
python3 test_system.py
```

### 3. Monitoramento
O sistema inclui monitoramento automático de:
- Status das APIs externas
- Recursos do sistema (CPU, memória, disco)
- Histórico de saúde
- Logs de erro

## 🚨 Solução de Problemas

### Bot não inicia
```bash
# Verifique configuração
python3 test_config.py

# Verifique logs
tail -f logs/socialbot.log

# Verifique variáveis de ambiente
echo $TELEGRAM_BOT_TOKEN
```

### Erro na API do Instagram
- Confirme se a conta é Business/Creator
- Verifique se as credenciais estão corretas
- Confirme se o app está aprovado pela Meta

### Erro na IA
- Verifique se a chave da Google AI está correta
- Confirme se há créditos disponíveis
- Verifique se a API está ativa

### Problemas de rede
- Verifique firewall e proxy
- Confirme conectividade com APIs externas
- Teste com `curl` ou `wget`

## 📊 Monitoramento em Produção

### 1. Logs estruturados
O sistema gera logs em formato estruturado para facilitar análise:
- Timestamp ISO 8601
- Nível de log (DEBUG, INFO, WARNING, ERROR)
- Módulo e função
- Contexto da operação

### 2. Métricas de saúde
- Uptime do sistema
- Status das APIs externas
- Performance de recursos
- Histórico de falhas

### 3. Alertas
Configure alertas para:
- Falhas críticas de API
- Alto uso de recursos
- Erros de autenticação
- Timeouts de operação

## 🔒 Segurança

### 1. Variáveis de ambiente
- **NUNCA** commite o arquivo `.env`
- Use segredos do provedor de nuvem
- Rotacione credenciais regularmente

### 2. Rede
- Use HTTPS para todas as comunicações
- Configure firewall adequadamente
- Monitore tentativas de acesso não autorizado

### 3. Dados
- Não armazene dados sensíveis em logs
- Use mascaramento para credenciais
- Implemente auditoria de acesso

## 📈 Escalabilidade

### 1. Horizontal
- Múltiplas instâncias do bot
- Load balancer para distribuição
- Cache compartilhado para sessões

### 2. Vertical
- Aumentar recursos da instância
- Otimizar uso de memória
- Implementar pooling de conexões

### 3. Assíncrono
- Processamento em background
- Filas para operações pesadas
- Timeouts configuráveis

## 🔄 Atualizações

### 1. Deploy contínuo
```bash
# Com GitHub Actions
git push origin main

# Com Docker
docker-compose pull
docker-compose up -d
```

### 2. Rollback
```bash
# Para versão anterior
docker-compose down
docker tag socialbot:previous socialbot:latest
docker-compose up -d
```

### 3. Migração de dados
- Backup antes de atualizações
- Scripts de migração
- Validação pós-migração

## 📞 Suporte

Para problemas de deploy:
1. Verifique os logs do sistema
2. Execute os scripts de teste
3. Consulte a documentação
4. Abra uma issue no GitHub

---

**Deploy bem-sucedido! 🎉**
