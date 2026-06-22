class Tarefa():
    def __init__(self, titulo, concluida=False, prioridade="baixa"):
        self.titulo = titulo
        self.concluida = concluida
        self.prioridade = prioridade

    def listar_tarefas(self):
        return f"Título: {self.titulo}"    
    
    def to_dict(self):
        return {
            "titulo": self.titulo,
            "concluida": self.concluida,
            "prioridade": self.prioridade
        }

def listar_tarefas(tarefas):
    for indice, tarefa in enumerate(tarefas):
        status = "Concluída" if tarefa.concluida else "Pendente"
        print(f"{indice}: {tarefa.listar_tarefas()}: [{status}]: , Prioridade: {tarefa.prioridade}")

def concluir_tarefa(lista, indice):
    lista[indice].concluida = True  

def adicionar_tarefa(lista, titulo):
    lista.append(Tarefa(titulo))

def remover_tarefa(lista, indice):
    lista.pop(indice)