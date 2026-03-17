# Task Manager v1.0 - Aula 07
# Estrutura Condicional: Validação e Decisões Complexas

# Armazenar tarefas (por enquanto em memória)
tarefas = []

# Loop infinito até o usuário escolher sair
while True:
    # Exibir menu
    print("\n=== TASK MANAGER v1.0 ===")
    print("1 - Criar tarefa")
    print("2 - Listar tarefas")
    print("3 - Sair")
    

    opcao = input("\nEscolha uma opção: ")

    
    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida! Digite 1, 2, 3 ou 4")
        continue

    
    if opcao == "1":
        
        nome = input("Nome da tarefa: ")
        if nome and nome.strip():  
            tarefas.append(nome.strip())
            print(f"Tarefa '{nome.strip()}' criada com sucesso!")
        elif not nome:
            print("Nome da tarefa não pode ser vazio!")
        else:
            print("Nome da tarefa contém apenas espaços!")

    elif opcao == "2":
        # Subfunção: listar tarefas
        if len(tarefas) == 0:
            print("Nenhuma tarefa registrada ainda")
        else:
            print(f"\nVocê tem {len(tarefas)} tarefa(s)")
            print("Suas tarefas:")
            for i, tarefa in enumerate(tarefas, 1):
                print(f"  {i}. {tarefa}")

    elif opcao == "3":
        # Subfunção: sair
        print(" Até logo!")
        break

               
