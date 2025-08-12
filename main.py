from langchain.agents import AgentExecutor
from agente import AgenteOpenAiFunctions

pergunta = "Quais os dados da Ana?"
pergunta = "Quais os dados da Lara?"
pergunta = "Quais os dados da Ana e da Lara?"
pergunta = "Crie um perfil acadêmico para a Ana e Lara e os compare."
pergunta = "Quais os dados da USP?"
pergunta = "Dentre uni camp e USP, qual vc recomenda para Ana?"
pergunta = "Quais as faculdades com melhores chances para Ana ingressar?"
pergunta = "Dentre todas as faculdades existentes, quais Ana possui mais chances de entrar?"
pergunta = "Além das faculdades preferidas por Ana, existem outras. Considerando todo este , quais Ana possui mais chances de entrar?"

agente = AgenteOpenAiFunctions()
executor = AgentExecutor(agent=agente.agente, tools=agente.tools, verbose=True) #type: ignore
resposta = executor.invoke({"input": pergunta})
print(resposta)