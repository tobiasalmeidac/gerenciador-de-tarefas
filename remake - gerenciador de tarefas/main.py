from gerenciador import GerenciadorDeTarefas

ger = GerenciadorDeTarefas()
while True:
    acao = int(input("-----------------------------" \
                "|Gerenciador de tarefas| " \
                "|1-Carregar arquivos| " \
                "|2-Listar tarefas| " \
                "|3-Obter próxima tarefa| " \
                "|4-Criar nova tarefa| " \
                "|5-Sair|"))

    match acao:
        case 1:
            ger.carregar()
        case 2:
            ger.listar_tarefas()
        case 3:
            print(str(ger.obter_proxima_tarefa()))
        case 4:
            ger.nova_tarefa(input("insira a descrição da nova tarefa"), input("insira a prioridade (normal | urgente)"))