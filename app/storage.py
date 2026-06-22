import json
from app.models import Tarefa

def salvar_tarefas(lista):
    dados = [tarefa.to_dict() for tarefa in lista]

    with open('dados.json', 'w', encoding='utf-8') as file:
        json.dump(
            dados,
            file,
            ensure_ascii=False,
            indent=4
        )

def carregar_tarefas():
    try:
        with open('dados.json', 'r', encoding='utf-8') as file:
            dados = json.load(file)
            return [Tarefa(**tarefa) for tarefa in dados]
    except FileNotFoundError:
        return []