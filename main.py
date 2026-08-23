import json
import os

arquivo_banco = "tarefas.json"

def carregar_tarefas():
    if not os.path.exists(arquivo_banco):
        return[]

    try:
        with open(arquivo_banco, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except Exception:
        return[]
    
def salvar_tarefas(tarefas):
        with open(arquivo_banco, "w", encoding="utf-8") as arquivo:
            json.dump(tarefas, arquivo, indent=4,)

def adicionar_tarefa(tarefas):
    titulo = input("Digite uma tarefa que deseja registrar: ").strip()

    if not titulo:
        print("A tarefa nao pode ser vazia!")
        return
    
    novo_id = len(tarefas) + 1
    nova_tarefa = {"id": novo_id, "titulo": titulo, "concluida": False}

    tarefas.append(nova_tarefa)
    salvar_tarefas(tarefas) 
    print(f" Tarefa '{titulo}' adicionada com sucesso!")

def listar_tarefas(tarefas):
    if not tarefas:
        print("\n Nenhuma tarefa cadastrada.")
        return

    print("\n-- SUA LISTA DE TAREFAS --")
    for tarefa in tarefas:
        status = "✔️" if tarefa["concluida"] else "❌"
        print(f"[{tarefa['id']}] {tarefa['titulo']} - [{status}]")


def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return

    try:
        id_busca = int(
            input("\nDigite o ID da tarefa que deseja marcar como concluída: ")
        )
    except ValueError:
        print(" Por favor, digite um número de ID válido.")
        return

    for tarefa in tarefas:
        if tarefa["id"] == id_busca:
            tarefa["concluida"] = True
            salvar_tarefas(tarefas)
            print(
                f" Tarefa '{tarefa['titulo']}' marcada como concluída com sucesso!"
            )
            return

    print(" Nenhuma tarefa foi encontrada com esse ID.")

def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    if not tarefas:
        return

    try:
        id_busca = int(input("\nDigite o ID da tarefa que deseja remover: "))
    except ValueError:
        print(" Por favor, digite um número de ID válido.")
        return

    tarefa_removida = False

    for tarefa in tarefas:
        if tarefa["id"] == id_busca:
            tarefas.remove(tarefa)
            tarefa_removida = True
            print(f" Tarefa '{tarefa['titulo']}' removida com sucesso!")
            break

    if not tarefa_removida:
        print(" Nenhuma tarefa foi encontrada com esse ID.")
        return

    for indice, tarefa in enumerate(tarefas, start=1):
        tarefa["id"] = indice

    salvar_tarefas(tarefas)

def menu():
    tarefas = carregar_tarefas()

    while True:
        print("\n-- MENU DE TAREFAS --")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Concluir tarefa")
        print("4. Remover tarefa")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            remover_tarefa(tarefas)
        elif opcao == "5":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Por favor, escolha uma opção válida.")

if __name__ == "__main__":
    menu()
