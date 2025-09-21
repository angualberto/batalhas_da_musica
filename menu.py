
def mostrar_menu():
    while True:
        print("\n=== Menu Principal ===")
        print("1. Jogar")
        print("2. Configurações")
        print("3. Sobre")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            jogar()
        elif opcao == "2":
            configuracoes()
        elif opcao == "3":
            sobre()
        elif opcao == "4":
            print("Saindo do jogo...")
            break
        else:
            print("Opção inválida! Tente novamente.")

def jogar():
    print("Iniciando o jogo...")  # Aqui vai a lógica do jogo

def configuracoes():
    print("Abrindo configurações...")  # Aqui você adiciona ajustes do jogo

def sobre():
    print("Este é um jogo exemplo em Python.")  # Informações do jogo

# Chamar o menu
mostrar_menu()
