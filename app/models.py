class Tarefa:
    def __init__(self, titulo, concluida=False, prioridade="Média"):
        self.titulo = titulo
        self.concluida = concluida
        self.prioridade = prioridade
    
    def to_dict(self):
        return {
            "titulo": self.titulo,
            "concluida": self.concluida,
            "prioridade": self.prioridade
        }