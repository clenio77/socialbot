# Plano de Implementação: SocialBot - Automação de Conteúdo para Instagram

**Projeto:** SocialBot  
**Metodologia:** BMAD-METHOD (Business, Model, Application, Deployment)  
**Autor:** Gemini  
**Data:** 24 de agosto de 2025

---

## Visão Geral do Projeto

O SocialBot é um assistente de automação para criadores de conteúdo. Através de uma interface simples no Telegram, o usuário poderá enviar uma mídia (foto ou vídeo) e um prompt de comando. O bot utilizará inteligência artificial para aprimorar o design da mídia, gerar legendas e hashtags relevantes, e publicará o resultado final diretamente no Instagram como um Story ou Reel, otimizando o fluxo de trabalho de postagem.

---

## 1. B - Business & Goals (Negócio e Objetivos)

### 1.1. Problema a Ser Resolvido
Criadores de conteúdo gastam um tempo considerável no processo de edição de mídias, criação de legendas criativas, pesquisa de hashtags e na própria postagem. Este processo manual é repetitivo e limita a frequência e a consistência das publicações.

### 1.2. Objetivos de Negócio
- **Otimizar o tempo:** Reduzir drasticamente o tempo gasto por postagem.
- **Aumentar a consistência:** Facilitar publicações mais frequentes e consistentes.
- **Melhorar o engajamento:** Gerar legendas e hashtags otimizadas por IA para potencializar o alcance e a interação.
- **Simplificar o processo:** Centralizar o fluxo de trabalho em uma única plataforma (Telegram).

### 1.3. Requisitos Funcionais (RF)
- **RF-01:** O bot deve ser capaz de receber arquivos de mídia (imagem e vídeo) via Telegram.
- **RF-02:** O bot deve ser capaz de receber uma mensagem de texto (prompt) do usuário associada à mídia enviada.
- **RF-03:** O bot deve se conectar a uma API de IA Generativa (ex: Google Gemini API) para processar o prompt.
- **RF-04:** A IA deve gerar 3 sugestões de legendas e um conjunto de 15-20 hashtags relevantes com base na mídia e no prompt.
- **RF-05:** (Opcional/Avançado) A IA deve aplicar melhorias de design ou filtros na imagem/vídeo com base no prompt (ex: "deixe com um tom mais cinematográfico").
- **RF-06:** O bot deve apresentar as opções geradas (legendas, hashtags, mídia modificada) para aprovação do usuário.
- **RF-07:** Após a aprovação, o bot deve se conectar à API do Instagram.
- **RF-08:** O bot deve ser capaz de postar a mídia como um Story.
- **RF-09:** O bot deve ser capaz de postar a mídia como um Reel (com a legenda e hashtags).
- **RF-10:** O bot deve notificar o usuário sobre o sucesso ou falha da postagem.

### 1.4. Requisitos Não-Funcionais (RNF)
- **RNF-01 (Segurança):** As chaves de API (Telegram, IA, Instagram) devem ser armazenadas de forma segura, nunca expostas no código-fonte.
- **RNF-02 (Usabilidade):** A interação com o bot deve ser intuitiva, com mensagens claras e guiadas.
- **RNF-03 (Desempenho):** O tempo de processamento (IA + postagem) não deve exceder 90 segundos por requisição.
- **RNF-04 (Confiabilidade):** O bot deve lidar com erros de forma graciosa (ex: falha na API do Instagram) e informar o usuário adequadamente.

---

## 2. M - Model & Architecture (Modelo e Arquitetura)

### 2.1. Arquitetura Geral
A arquitetura será baseada em microsserviços ou módulos desacoplados, orquestrados por um serviço principal do bot.

`Usuário -> Telegram API -> Servidor do Bot (Python) -> Google Gemini API -> Servidor do Bot -> Instagram Graph API -> Postagem`

### 2.2. Stack Tecnológico Proposto
- **Linguagem:** Python 3.10+
- **Framework do Bot:** `python-telegram-bot`
- **IA Generativa:** API do Google Gemini (para texto e, futuramente, visão/imagem).
- **Manipulação de Mídia:** `Pillow` (para imagens) e `MoviePy` ou `FFmpeg` (para vídeos).
- **API do Instagram:** Instagram Graph API.
- **Hospedagem:** Servidor Cloud (ex: Google Cloud Run, AWS EC2/Lambda, Heroku).
- **Banco de Dados (Opcional):** SQLite (para prototipagem) ou PostgreSQL (para produção) para armazenar histórico de postagens e preferências de usuário.

### 2.3. Fluxo de Dados Detalhado
1.  Usuário envia uma foto/vídeo para o bot no Telegram.
2.  O bot entra em um estado de "aguardando prompt" para aquele usuário.
3.  Usuário envia a mensagem de texto (prompt).
4.  O servidor do bot recebe o prompt, associa-o à mídia e envia ambos para a API do Gemini.
5.  A API do Gemini retorna os dados estruturados (JSON com `captions: []` e `hashtags: []`).
6.  O bot formata e envia as sugestões para o usuário no Telegram usando botões `inline`.
7.  O usuário seleciona a legenda e o tipo de postagem (Story/Reel).
8.  O servidor do bot inicia o processo de postagem na API do Instagram.
    - **Atenção:** A automação de postagens no Instagram, especialmente Reels e Stories, requer o uso da **Instagram Graph API**, que por sua vez exige que a conta do Instagram seja uma **Conta Profissional (Business ou Creator)**. A equipe deve estudar a documentação da Meta cuidadosamente para garantir a conformidade.
9.  A API do Instagram confirma a postagem.
10. O bot envia uma mensagem de sucesso com o link da postagem (se disponível) ou uma mensagem de erro detalhada.

---

## 3. A - Application & Development (Aplicação e Desenvolvimento)

### 3.1. Estrutura de Módulos do Projeto
```
/socialbot
|-- .env.example
|-- .gitignore
|-- main.py             # Ponto de entrada, inicializa o bot
|-- requirements.txt
|
|-- /bot
|   |-- __init__.py
|   |-- handlers.py       # Lógica para lidar com comandos e mensagens
|   |-- conversations.py  # Gerencia o fluxo da conversa (envio de mídia, prompt, etc.)
|
|-- /ai
|   |-- __init__.py
|   |-- generator.py      # Módulo para interagir com a API do Gemini
|
|-- /instagram
|   |-- __init__.py
|   |-- api.py            # Módulo para interagir com a Instagram Graph API
|   |-- uploader.py       # Lógica para upload de Reels e Stories
|
|-- /media
|   |-- __init__.py
|   |-- processor.py      # Funções para processar/editar imagens e vídeos
|
|-- /config
    |-- __init__.py
    |-- settings.py       # Carregamento de variáveis de ambiente e configurações
```

### 3.2. Fases de Desenvolvimento (Sprints)
- **Fase 1: Core do Bot e Telegram**
  - Configurar o bot no Telegram (BotFather).
  - Implementar `handlers.py` para receber mídias e mensagens.
  - Criar o fluxo de conversa inicial.
  - **Entregável:** Um bot que recebe e armazena temporariamente uma mídia e um prompt.

- **Fase 2: Integração com IA Generativa**
  - Implementar `generator.py` para se conectar à API do Gemini.
  - Enviar a mídia (se a API suportar análise de imagem) e o prompt.
  - Receber e validar as legendas e hashtags geradas.
  - **Entregável:** Bot capaz de sugerir legendas e hashtags com base nos inputs do usuário.

- **Fase 3: Integração com Instagram**
  - Configurar um App de Desenvolvedor da Meta.
  - Implementar a autenticação OAuth 2.0 para a Instagram Graph API.
  - Implementar a lógica em `uploader.py` para postar um Story simples (imagem).
  - Implementar a lógica para postar um Reel (vídeo + legenda).
  - **Entregável:** Bot capaz de postar uma mídia pré-definida no Instagram.

- **Fase 4: Integração Completa e Testes**
  - Unir todas as fases: o conteúdo gerado pela IA é postado no Instagram.
  - Implementar o fluxo de aprovação do usuário.
  - Realizar testes end-to-end.
  - Refinar a usabilidade e o tratamento de erros.
  - **Entregável:** Versão beta funcional do SocialBot.

---

## 4. D - Deployment & Delivery (Implantação e Entrega)

### 4.1. Infraestrutura e Hospedagem
- O bot será hospedado em um serviço de nuvem que suporte aplicações Python de longa duração.
- **Sugestão:** Google Cloud Run, configurado para uma instância sempre ativa (mínimo 1) para responder rapidamente às mensagens do Telegram via webhooks.

### 4.2. CI/CD (Continuous Integration/Continuous Deployment)
- Utilizar GitHub Actions para automação.
- **Workflow de CI:** A cada `push` para a branch `main`, rodar testes automatizados (unitários e de integração).
- **Workflow de CD:** Após a aprovação dos testes, fazer o deploy automático da nova versão para o ambiente de produção (Cloud Run).

### 4.3. Monitoramento e Logs
- Configurar um sistema de logging centralizado (ex: Google Cloud Logging).
- Criar alertas para erros críticos (ex: falhas de API, crashes da aplicação) para notificar a equipe de desenvolvimento imediatamente.

### 4.4. Próximos Passos para a Equipe
1.  **Setup Inicial:** Clonar o repositório, criar e configurar o arquivo `.env` com as chaves de API (placeholders iniciais).
2.  **Desenvolvimento - Fase 1:** Iniciar o desenvolvimento do core do bot, seguindo a estrutura de módulos definida.
3.  **Pesquisa de API:** Um membro da equipe deve ser designado para pesquisar e prototipar a integração com a Instagram Graph API, focando nos endpoints de upload de Reels e Stories, para identificar desafios e limitações o mais cedo possível.
4.  **Reunião de Kick-off:** Agendar uma reunião para revisar este plano, atribuir tarefas e esclarecer dúvidas.
