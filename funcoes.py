from colorama import init, Fore, Style
from database import insert_task, select, update, delete, dash_pendentes_concluidas


init(autoreset=True)



# criar as defs 

def cad_tasks():
    t = input("Título: ")
    d = input("Descrição: ")
    p = input("Prioridade (Baixa/Média/Alta): ") or "Média"
    insert_task(t, d, p)
    print("Tarefa Cadastrada com sucesso!")



def lista_tasks():
    tasks = select()
    
    if tasks:
        for t in tasks:
            print(f"Titulo: {t[1]}\nDescrição: {t[2]}\nPrioridade: {t[3]}")
            print("-" * 20)
    else:
        print("Nenhuma tarefa cadastrada.\n")


def atualiza_tasks():
    lista_tasks()
    id = int(input("Digite o ID da tarefa: "))
    nv_status = input("Novo status: (Pendente/Concluída): ")
    update(id, nv_status)
    print("Tarefa atualizada com sucesso!\n")




def delete_task():
    id = int(input("Digite o ID da tarefa: "))
    confirm = input("Confirma a exclusão? (S/N): ").strip().upper()

    if confirm.upper() == 'S':
        delete(id)
        print("Tarefa excluída com sucesso!")
    else:
        print("Exclusão Cancelada")


def relatorio():
    retorno = dash_pendentes_concluidas()

    if retorno:
        total = sum([r[1] for r in retorno])
        print("\n=== RELATÓRIO DE TAREFAS ===")
        for status, count in retorno:
            percent = (count / total) * 100
            print(f"{status}: {count} tarefas ({percent:.1f}%)")
        print(f"Total de tarefas {total}\n")

    else:
        print("Nenhuma tarefa cadastrada!\n")



def menu():
        print("==========================================================")
        print(Fore.LIGHTBLUE_EX +" ANOTA TASK - GERENCIADOR DE TAREFAS ")
        print("==========================================================")
        print()

        # add as opções do menu
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Atualizar tarefa")
        print("4 - Excluir tarefa")
        print("5 - Relatorio (pendentes x concluidas)")
        print("6 - Sair")




def menu():
    while True:
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Atualizar tarefa")
        print("4 - Excluir tarefa")
        print("5 - Relatório")
        print("6 - Sair")

        op = int(input("Digite a opção desejada: "))

        match op:

         case 1:
            print(15*'=')
            print("Cadastrar Tarefa")
            print(15*'=')

            cad_tasks()
         case 2:
            print(15*'=')
            print("Listar Tarefas")
            print(15*'=')

            lista_tasks()
         case 3:
            print(15*'=')
            print("Atualizar Tarefas")
            print(15*'=')

            atualiza_tasks()

         case 4:
            print(15*'=')
            print("Deletar Tarefas")
            print(15*'=')

            delete_task()


         case 5:
            relatorio()

         case 6:
            print("Sistema encerrado...")
            break

         case _:
            print("Opção inválida")
            return