import os
import pandas as pd
import json
from typing import List
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.tools import BaseTool

def busca_dados_da_universidade(universidade: str):
    dados = pd.read_csv("documentos/universidades.csv")
    dados["NOME_FACULDADE"] = dados["NOME_FACULDADE"].str.lower()
    dados_encontrados = dados[dados["NOME_FACULDADE"] == universidade]
    if dados_encontrados.empty:
        return {}
    return  dados_encontrados.iloc[:1].to_dict()

def busca_dados_das_universidades():
    dados = pd.read_csv("documentos/universidades.csv")
    return  dados.to_dict()

class ExtratorDeUniversidade(BaseModel):
    universidade: str = Field(description="O nome da universidade informada, sempre em letras minúsculas.")


class DadosDeUniversidade(BaseTool):
    name: str = "DadosDeUniversidade"
    description: str = """Esta ferramenta extrai os dados de uma universidade de acordo com seu nome.
                    Passe para esta ferramenta, como argumento, o nome da universidade. 
                    """
    def _run(self, input: str) -> str:
        llm = ChatOpenAI(model = "gpt-4o", api_key = os.getenv("OPENAI_API_KEY"))  # type: ignore
        parser = JsonOutputParser(pydantic_object=ExtratorDeUniversidade)
        template = PromptTemplate(template="""Você deve e extrair o nome da universidade informada em letras minúsculas.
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
        universidade = resposta["universidade"]
        universidade = universidade.lower().strip()
        dados = busca_dados_da_universidade(universidade)
        print(dados)
        return json.dumps(dados)

class TodasUniversidades(BaseTool):
    name: str = "TodasUniversidades"
    description: str = """Carrega os dados de todas as universidades para finalidades diversas. Não são necessários parâmetros de entrada. 
                    """
    def _run(self, input: str):
        universidades = busca_dados_das_universidades()
        return universidades