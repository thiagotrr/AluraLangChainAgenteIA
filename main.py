from langchain.agents import AgentExecutor
from agente import AgenteOpenAiFunctions

pergunta = "Quais os dados da Ana?"
pergunta = "Quais os dados da Lara?"
pergunta = "Quais os dados da Ana e da Lara?"
pergunta = "Crie um perfil acadêmico para a Ana e Lara e os compare."

agente = AgenteOpenAiFunctions()
executor = AgentExecutor(agent=agente.agente, tools=agente.tools, verbose=True) #type: ignore
resposta = executor.invoke({"input": pergunta})
print(resposta)