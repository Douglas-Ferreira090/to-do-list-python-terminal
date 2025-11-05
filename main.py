
def mostrar_menu():
    print('\n=== SISTEMA DE TEREFAS ===')
    print('1 - Adicionar tarefa ')
    print('2 - Listar terefas ')
    print('3 - Marcar terefa como concluída ')
    print('4 - Remover terefa ')
    print('0 - Sair ')

    def carregar_terefa():
        try:
            with open('tanks.txt', 'w') as file:
                return [linha.strip() for linha in file]
        except FileNotFoundError:
            return []
    def salvar_tarefas(tarefas):
        with open('tanks.txt', 'w') as file:
            for tarefa in tarefas:
                file.write(tarefa + '\n')

    tarefas = carregar_terefa()

    while True:
        mostrar_menu()
        opcao = input('Escolha um opção: ')

        if opcao == '1':
            tarefa = input('Digite a terefa: ')
            tarefas.append('[ ]' + tarefa)
            salvar_tarefas(tarefa)
            print('Tarefa adicionada! ')

        elif opcao == '2':
            print('\n Lista de tarefas: ')
            for i, tarefa in enumerate(tarefas):
                print(f'{i+1}.{tarefa}')

        elif opcao == '3':
            indice = int(input('Número da tarefa concluída: ')) - 1
            tarefas[indice] = tarefas[indice].replace('[]', '[X]')
            salvar_tarefas(tarefas)
            print('Tarefa conclída! ')

        elif opcao == '4':
            indice = int(input('Número da tarefa para remover: ')) - 1
            tarefas.pop(indice)
            salvar_tarefas(tarefas)
            print('Tarefa removida! ')

        elif opcao == '0':
            print('Saindo...' )
            break

        else:
            print('Opção inválida! ')
