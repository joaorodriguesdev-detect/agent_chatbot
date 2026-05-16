# 🤖 Spotted Social - Agente de Suporte Inteligente (Spottinho)

Este repositório contém o esqueleto isolado e funcional de um **Agente de IA de Suporte Virtual** desenvolvido para a plataforma **Spotted Social**. O agente, apelidado de *Spottinho*, utiliza a arquitetura de sistemas multi-agentes para interpretar dúvidas de novos usuários e buscar respostas em tempo real dentro de uma base de conhecimento (manual da plataforma), utilizando técnicas avançadas de IA generativa.

O projeto foi desenhado de forma modular, permitindo que este ecossistema de agentes rode de forma 100% isolada antes de ser integrado como um endpoint em um backend corporativo (ex: FastAPI).

---

## 🚀 Tecnologias Utilizadas

* **Python 3.12+** (Ambiente gerenciado via `uv` para máxima performance e isolamento)
* **CrewAI** (Framework de orquestração de agentes e tarefas)
* **Google Gemini API** (`gemini-2.5-flash` utilizado como LLM principal pelo alto desempenho em chamadas de função)
* **Qwen 2.5 Coder / Ollama** (Suporte nativo homologado para execução e testes em ambiente 100% local/offline)

---

## 🧠 Arquitetura e Conceitos Aplicados

O projeto não é apenas um chatbot baseado em prompts estáticos; ele implementa conceitos modernos de engenharia de IA:

1.  **Padrão ReAct (Reasoning and Acting):** O agente avalia a dúvida do usuário, "raciocina" se possui a informação e toma a decisão de executar uma ação caso necessário.
2.  **Function Calling (Tools):** O LLM intercepta a necessidade de dados e invoca de forma autônoma a função Python `@tool` criada no código para ler o manual interno.
3.  **Separação de Papéis (CLT Style):** Estrutura dividida estritamente entre `Agent` (definição de persona, cargo e objetivos), `Task` (ordem de serviço e formato esperado de saída) e `Crew` (orquestração sequencial).

---

## 📂 Estrutura do Diretório

```text
chatbot/
├── .venv/               # Ambiente virtual isolado (ignorado no git)
├── .gitignore           # Blindagem de arquivos de cache e chaves de API
├── main.py              # Código-fonte principal do Agente, Tasks e Tools
└── requirements.txt     # Dependências diretas do projeto