from multiprocessing import process
import os
import sys
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool


# Gambiarra pq o cursor e burro, faz com que o cursor olhe dentro da pasta do chatbot e olhe para a pasta ver ser as bibliotecas estao ali

venv_path = os.path.join(os.path.dirname(__file__), ".venv", "Lib", "site-packages")
if os.path.exists(venv_path) and venv_path not in sys.path:
    sys.path.insert(0, venv_path)


os.environ["GEMINI_API_KEY"] = "AIzaSyAR2yfeblDvZDf_kmnnwzOiru1jW86GPC8"

#  modelo local (  llama )

meu_llm_gemini = LLM(
    #parametros
    model="gemini/gemini-2.5-flash",
    temperature=0
)

# extensao do agent
@tool("Buscar manual da Spotted Social")
def buscar_manual_plataforma(query: str) -> str:
    """Consulta o manual interno da Spotted para responder a duvida do pessoal."""
    
    # Dicionario de conhecimento
    conhecimento = {
        "como postar": "Para Spottar um 'Spotted' vá na tela inicial, clique no botão '+', escreva sua mensagem e escolha se quer enviar anonimamente ou revelando seu perfil.",
        "anonimato": "o anonimato é 100% garantido. Nenhum usuário ou admin comum consegue ver quem enviou.",
        "moedas / pontos": "voce ganha pontos engajando na plataforma..."
    }

    query_lower = query.lower()
    
    # Busca inteligente: Se a palavra chave estiver contida na busca do agente, ou vice-versa
    for chave, resposta in conhecimento.items():
        if chave in query_lower or query_lower in chave or "anonim" in query_lower:
            return resposta

    return "A informação não foi encontrada no manual interno da Spotted Social"

# definição de agente (aqui que ele vira clt kkkkkkkk)

suporte_spotted_agent = Agent(

    role="Assistente de suporte da Spotted Social",
    goal="Ajudar novos usuarios a entenderem como usar a Spotted Social explicando os recursos de forma clara e amigavel e descontraida",
    backstory=(
        "Voce é o Spottinho o assistente virtual da rede Spotted Social. "
        "Voce conhece a plataforma de ponta a ponta, é jovem, usa uma linguagem moderna"
        "Gosta de ajudar a galera a interagir de forma segura e divertida"
    ),
    tools=[buscar_manual_plataforma],
    llm=meu_llm_gemini,
    verbose=True,
    memory=False,
    stop_words=["Observation:"]
)

#trabalho pra ele ( trablha clt )

# trabalho pra ele ( trabalha clt )
responder_duvida_task = Task(
    description=(
        "Você recebeu a seguinte dúvida de um usuário da Spotted Social: '{pergunta_usuario}'.\n"
        "PASSO 1: Use IMEDIATAMENTE a ferramenta 'Buscar manual da Spotted Social' para descobrir a resposta real.\n"
        "PASSO 2: Pegue o texto bruto que a ferramenta te devolver e reescreva para o usuário.\n"
        "ATENÇÃO: Não responda com códigos, JSONs ou chaves funcionais. Responda APENAS com texto puro, de forma amigável, descontraída e usando emojis."
    ),
    expected_output="Uma resposta final em texto puro e amigável (com emojis), explicando diretamente se o admin consegue ver ou não a publicação.",
    agent=suporte_spotted_agent
)

# os patrao ( agentes )

crew = Crew(

    agents=[suporte_spotted_agent],
    tasks=[responder_duvida_task],
    process=Process.sequential

)


if __name__ == "__main__":
    input_dados = {
        "pergunta_usuario": "Como funciona o anonimato na plataforma? O admin consegue me descobrir?"
    }

    print("iniciando agente")
    resultado = crew.kickoff(inputs=input_dados)
    print(resultado)