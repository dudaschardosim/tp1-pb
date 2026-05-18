#Lista de tarefas
tarefas = []
proximo_id = 1


def adicionar_tarefa(titulo, descricao, prazo="", urgencia="Normal"):
    """
    Adiciona uma nova tarefa.
    """
    global proximo_id
    
    tarefa = {
        "id": proximo_id,
        "titulo": titulo,
        "descricao": descricao,
        "data_criacao": "hoje", 
        "status": "Pendente",
        "prazo": prazo,
        "urgencia": urgencia
    }

    tarefas.append(tarefa)
    proximo_id += 1


def listar_tarefas():
    """
    Lista todas as tarefas.
    """
    if len(tarefas) == 0:
        print("Nenhuma tarefa encontrada.")
    else:
        for tarefa in tarefas:
            print(f"""
ID: {tarefa['id']}
Titulo: {tarefa['titulo']}
Descrição: {tarefa['descricao']}
Status: {tarefa['status']}
Data de Criação: {tarefa['data_criacao']}
Prazo: {tarefa['prazo']}
Urgência: {tarefa['urgencia']}
----------------------------""")


def concluir_tarefa(id_tarefa):
    """
    Marca tarefa como concluída pelo ID.
    """
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefa["status"] = "Concluída"
            return
    print("ID de tarefa não encontrado.")


def remover_tarefa(id_tarefa):
    """
    Remove tarefa pelo ID.
    """
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefas.remove(tarefa)
            return
    print("ID de tarefa não encontrado.")


#Menu
while True:
    print("1 - Adicionar")
    print("2 - Listar")
    print("3 - Concluir")
    print("4 - Remover")

    op = input("Escolha: ")

    if op == "1":
        titulo = input("Título: ")
        desc = input("Descrição: ")
        prazo = input("Prazo: ")
        urg = input("Urgência: ")
        adicionar_tarefa(titulo, desc, prazo, urg)

    elif op == "2":
        listar_tarefas()

    elif op == "3":
        id_tarefa = int(input("ID: "))
        concluir_tarefa(id_tarefa)

    elif op == "4":
        id_tarefa = int(input("ID: "))
        remover_tarefa(id_tarefa)

    else:
        print("Opção inválida.")