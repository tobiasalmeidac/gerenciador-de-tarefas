class Tarefa:
    def __init__(self, id, descricao, prioridade):
        self.id = id
        self.descricao = descricao
        self.prioridade = prioridade

class GerenciadorDeTarefas:
    def __init__(self):
        self.pilha_urgente = []
        self.fila_normal = []
        self.proximo_id = 1

    def nova_tarefa(self, descricao, prioridade):
        if prioridade not in ["urgente", "normal"]:
            return ValueError("prioridade precisa ser urgente ou normal")
        else:
            with open("tarefas.txt", "a") as tarefas_txt:
                tarefas_txt.write(f"{self.proximo_id};{descricao};{prioridade}")
                if prioridade == "urgente":
                    self.pilha_urgente.append()
