class Tarefa:
    def __init__(self, id, descricao, prioridade):
        self.id = id
        self.descricao = descricao
        self.prioridade = prioridade

    def __str__(self):
        return (f"{self.id} {self.descricao} {self.prioridade}")

class GerenciadorDeTarefas:
    def __init__(self):
        self.pilha_urgente = []
        self.fila_normal = []
        self.proximo_id = 1

    def nova_tarefa(self, descricao, prioridade):
        if prioridade not in ["urgente", "normal"]:
            raise ValueError("prioridade precisa ser urgente ou normal")
        
        tarefa = Tarefa(self.proximo_id, descricao, prioridade)

        if prioridade == "urgente":
            self.pilha_urgente.append(tarefa)
        elif prioridade == "normal":
            self.fila_normal.append(tarefa)

        with open("tarefas.txt", "a") as tarefas_txt:
            tarefas_txt.write(f"{self.proximo_id};{descricao};{prioridade}\n")

        self.proximo_id += 1

    def carregar(self):

        maior_id = 1
        try:
            with open("tarefas.txt", "r") as tarefas_txt:
                for linha in tarefas_txt:
                    linha = linha.strip() #o comando .strip() serve para remover espaços em branco de uma linha (pode ser espaço, tab, quebra de linha (\n), caso seja passado algum parametro como .strip("a"), todas as letras "a" serão removidas da string. o .strip() não remove espaços do meio da string, apenas do inicio e do final)
                    if not linha:
                        continue 
                    id_str, descricao, prioridade = linha.split(";") #aqui o id será salvo como uma string (ex.: "1" ou "6"), precisaremos transformar em int
                    id = int(id_str)

                    tarefa = Tarefa(id, descricao, prioridade)

                    if prioridade == "urgente":
                        self.pilha_urgente.append(tarefa)

                    elif prioridade == "normal":
                        self.fila_normal.append(tarefa)
                    
                    if id > maior_id:
                        maior_id = id

                self.proximo_id = maior_id + 1
        except FileNotFoundError: #caso seja a primeira execução o arquivo ainda não existe, portanto é preciso tratar este erro
            pass
    def obter_proxima_tarefa(self):
        proxima_tarefa = []
        if self.pilha_urgente:
            proxima_tarefa = self.pilha_urgente.pop()

        elif self.fila_normal: 
            proxima_tarefa = self.fila_normal.pop(0)

        else:
            pass
                
        return proxima_tarefa
    
    def listar_tarefas(self):
    
        if self.pilha_urgente:
            for tarefa in self.pilha_urgente:
                yield tarefa
                

        elif self.fila_normal:
            for tarefa in self.fila_normal:
                yield tarefa
                