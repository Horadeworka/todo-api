from app.services import *
from app.storage import *


tarefas = carregar_tarefas()
tarefas[0].prioridade = "baixa"
salvar_tarefas(tarefas)

while True:
    print("\nMenu:")
    print("1. Listar tarefas")
    print("2. Concluir tarefa")
    print("3. Adicionar tarefa")
    print("4. Remover tarefa")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefas = carregar_tarefas()
        listar_tarefas(tarefas)
    elif opcao == "2":
        indice = int(input("Digite o índice da tarefa a ser concluída: "))
        concluir_tarefa(tarefas, indice)
        salvar_tarefas(tarefas)
    elif opcao == "3":
        titulo = input("Digite o título da nova tarefa: ")
        adicionar_tarefa(tarefas, titulo)
        salvar_tarefas(tarefas)
    elif opcao == "4":
        indice = int(input("Digite o índice da tarefa a ser removida: "))
        remover_tarefa(tarefas, indice)
        salvar_tarefas(tarefas)
    elif opcao == "5":
        estatisticas(tarefas)
    elif opcao == "6":
        termo = str(input("Digite o termo:)"))
        lista_termos = buscar_termo(tarefas, termo)
        listar_tarefas(lista_termos)
    elif opcao == "7":
        break
    else:
        print("Opção inválida.")