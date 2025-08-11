import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import Tool
from langchain.agents import create_openai_tools_agent, create_react_agent
from langchain import hub
from estudante import DadosDeEstudante, PerfilAcademico

load_dotenv()
langsmith_api_key = os.environ.get("LANGSMITH_API_KEY")

class AgenteOpenAiFunctions: 
    def __init__(self):
        
        llm = ChatOpenAI(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY"))  # type: ignore
        dados_de_estudante = DadosDeEstudante()
        perfil_academico = PerfilAcademico()
        self.tools = [
            Tool(name = dados_de_estudante.name,
                func = dados_de_estudante.run,
                description = dados_de_estudante.description),
            Tool(name = perfil_academico.name,
                func = perfil_academico.run,
                description = perfil_academico.description)
        ]
        print(1)
        #llm, tools e um prompt que diga que tenho as tools!
        # prompt = hub.pull("hwchase17/openai-functions-agent")
        # self.agente = create_openai_tools_agent(llm, self.tools, prompt)

        prompt = hub.pull("hwchase17/react")
        self.agente = create_react_agent(llm, self.tools, prompt)
        