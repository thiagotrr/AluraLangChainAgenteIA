import os
import pandas as pd
import json
from typing import List
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.tools import BaseTool

def busca_dados_de_estudante(estudante):
    dados = pd.read_csv("documentos/estudantes.csv")
    dados_encontrados = dados[dados["USUARIO"] == estudante]
    if dados_encontrados.empty:
        return f"Não foram encontrados dados para o estudante '{estudante}'."
    return  dados_encontrados.iloc[:1].to_dict()

class ExtratorDeEstudante(BaseModel):
    estudante: str = Field(description="Nome do estudante informado, sempre em letras minúsculas. Exemplo: joão, pedro, bianca, etc.")

class DadosDeEstudante(BaseTool):
    name: str = "DadosDeEstudante"
    description: str = """Esta ferramenta extrai o histórico e preferências de um estudante de acordo com seu histórico.
                    Passe para esta ferramenta, como argumento, o nome do estudante. """
    
    def _run(self, input: str) -> str:
        llm = ChatOpenAI(model = "gpt-4o", api_key = os.getenv("OPENAI_API_KEY"))  # type: ignore
        parser = JsonOutputParser(pydantic_object=ExtratorDeEstudante)
        template = PromptTemplate(template="""Você deve analisar a {input} e extrair o nome informado em letras minúsculas.
                            Entrada:
                            --------------
                            {input}
                            --------------
                            
                            Fromato de saída:
                            {formato_saida}""", 
                            input_variables=["input"],
                            partial_variables={"formato_saida": parser.get_format_instructions()})
        chain = template | llm | parser
        resposta = chain.invoke({"input" : input})
        estudante = resposta["estudante"]
        estudante = estudante.lower()
        estudante = input.lower().strip()
        dados = busca_dados_de_estudante(estudante)
        print("Achei")
        print(dados)
        return json.dumps(dados)

class Nota(BaseModel):
    area: str = Field(description="Nome da área de conhecimento")
    nota: float = Field(description="Nota da área de conhecimento")

class PerfilAcademicoDeEstudante(BaseModel):
    nome: str = Field(description="Nome do estudante")
    ano_de_conclusao: int = Field(description="Ano de conclusão")
    notas: List[Nota] = Field("Lista de notas das disciplinas e áreas de conhecimento.")
    resumo: str = Field(description="""Resumo textual das principais características deste estudante para torná-lo único e com 
                        um ótimo potencial para ingressar nas faculdades. Exemplo: só este estudante tem 'bla bla bla' """)

class PerfilAcademico(BaseTool):
    name: str = "PerfilAcademico"
    description: str = """Cria o perfil acadêmico de um estudante. Esta ferramenta requer como entrada os dados de estudante informado.
            Esta ferramenta requer como entrada os dados do estudante;
            Esta ferramenta não é capaz de buscar os dados do estudante;
            Avisar que devem ser buscados os dados do estudante antes de invocar a ferramenta."""
    
    def _run(self, input: str) -> str:
        llm = ChatOpenAI(model = "gpt-4o", api_key = os.getenv("OPENAI_API_KEY"))  # type: ignore
        parser = JsonOutputParser(pydantic_object=PerfilAcademicoDeEstudante)
        template = PromptTemplate(template = """- Recupere os dados de um estudante e os formate para criar um perfil acadêmico.
                                  - Com os dados recuperados, identifique as opções de universidades sugeridas e cursos compatíveis com o interesse do aluno.
                                  - Destaque o perfil do aluno dando ênfase principalmente naquilo que faz sentido nas instituições de interesse.
                                  
                                  Persona: você é uma consultora de carreira e precisa indicar detalhes e riqueza, porém indo direto ao ponto para o estudante.
                                  Informações atuais do estudante:
                                  
                                  {dados_do_estudante},
                                  {formato_de_saida}  """,
                                  input_variables=["dados_do_estudante"],
                                  partial_variables={"formato_de_saida": parser.get_format_instructions()}
                                  )
        chain = template | llm | parser
        resposta = chain.invoke({"dados_do_estudante" : input})
        return resposta