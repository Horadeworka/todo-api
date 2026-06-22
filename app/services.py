from app.models import Tarefa

def listar_tarefas(tarefas):
    for indice, tarefa in enumerate(tarefas):
        status = "Concluída" if tarefa.concluida else "Pendente"
        print(f"{indice}: {tarefa.titulo}: [{status}]:, Prioridade: {tarefa.prioridade}")

def concluir_tarefa(lista, indice):
    lista[indice].concluida = True  

def adicionar_tarefa(lista, titulo, prioridade):
    lista.append(Tarefa(titulo, False, prioridade))

def remover_tarefa(lista, indice):
    lista.pop(indice)

def filtra_prioridade(lista, prioridade):
    return [tarefa for tarefa in lista if tarefa.prioridade == prioridade]

def filtra_pendentes(lista):
    return [tarefa for tarefa in lista if not tarefa.concluida]

def estatisticas(lista):
    total = len(lista)
    lconcluida = [tarefa for tarefa in lista if tarefa.concluida]
    concluida = len(lconcluida)
    pendente = total - concluida
    print(f"Total: {total}:, Concluidas: {concluida}:, Pendente: {pendente}")

def buscar_termo(lista, termo):
    termo_lower = termo.lower()
    return [tarefa for tarefa in lista if termo_lower in tarefa.titulo.lower()]