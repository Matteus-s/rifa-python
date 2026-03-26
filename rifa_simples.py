import random

limite_numeros = 0
valor_rifa = 0
data_sorteio = ""
resultado_sorteio = None

participantes = {}
admins = {}

print("Bem-vindo participante")


def menu_main():
    print("\n--- CENTRAL DE SORTEIOS ---")
    print("1 - Acessar / Criar uma rifa")
    print("2 - Participar de uma rifa")
    print("3 - Sair")

def menu_participante():
    print("1 - Participar")
    print("2 - Resultado do Sorteio")
    print("3 - Sair")

def menu_adm():
    print("1 - Login ")
    print("2 - Criar Conta ")
    print("3 - Sair")

def menu_admin_logado():
    print("\n--- PAINEL DA RIFA ---")
    print("1 - Criar rifa")
    print("2 - Ver números vendidos")
    print("3 - Sortear")
    print("4 - Sair")

def area_admin():
    while True:
        menu_adm()
        opcao = input("Seleção: ")

        if opcao == "1":
            login_admin()

        elif opcao == "2":
            print("Criar conta admin")
            criar_conta()

        elif opcao == "3":
            print("Sair")
            break

def login_admin():

    login = input("Login: ")
    senha = input("Senha: ")

    if login in admins and admins[login] == senha:

        print("Login realizado com sucesso!")
        painel_admin()

    else:
        print("Login ou senha incorretos!")

def criar_conta():

    print("\n--- CRIAR CONTA ADMIN ---")

    login = input("Novo login: ")
    
    if login in admins:
        print("Esse login já existe!")
        return

    senha = input("Nova senha: ")

    admins[login] = senha

    print("Conta criada com sucesso!")

def area_participante():
    while True:
        menu_participante()
        opcao = input("escolha ")

        if opcao == "1":
            print("Bem vindo!")
            participar()

        elif opcao == "2":
            print("Resultado do Sorteio")
            sortear()
            
        elif opcao == "3":
            print("Volta!")
            break
        else:
            print("Opção inválida")

def criar_rifa():
    global limite_numeros
    global valor_rifa
    global data_sorteio

    print("\n--- CRIAR RIFA ---")

    limite_numeros = int(input("Quantidade de números da rifa: "))
    valor_rifa = float(input("Valor de cada número: R$ "))
    data_sorteio = input("Data do sorteio: ")

    print("Rifa criada com sucesso!")

def painel_admin():

    while True:

        menu_admin_logado()
        opcao = input("Escolha: ")

        if opcao == "1":
            print("Criar uma Rifa")
            criar_rifa()

        elif opcao == "2":
            print("participantes da Rifa")
            ver_numeros()

        elif opcao == "3":
            print("Sortear Rifa")
            sortear()

        elif opcao == "4":
            print("Saindo do painel...")
            break

        else:
            print("Opção inválida")
    
def participar():
    while True:
        if limite_numeros == 0:
            print("Nenhuma rifa criada ainda!")
            return
        
        numero_disponivel()

        print(f"\nValor do número: R$ {valor_rifa}")
        print(f"Data do sorteio: {data_sorteio}")
            
        nome = input("Qual é o seu nome: ")
        
        try:
            numero = int(input(f"Escolha um número (1 até {limite_numeros}): "))
        except:
              print("Digite apenas números!")
              continue

        if numero < 1 or numero > limite_numeros:
            print("Número inválido!")

        elif numero in participantes:
            print("Esse número já foi escolhido!")

        else:
            participantes[numero] = nome
            print(f"{nome} escolheu o número {numero}")
            break


def ver_numeros():

    vendidos = len(participantes)
    disponiveis = limite_numeros - vendidos

    print("\n--- STATUS DA RIFA ---")
    print(f"Total de números: {limite_numeros}")
    print(f"Números vendidos: {vendidos}")
    print(f"Números disponíveis: {disponiveis}")

    escolha = input("\nDeseja ver quem comprou cada número? (s/n): ")

    if escolha.lower() == "s":

        if not participantes:
            print("Nenhum número foi escolhido ainda.")
        else:
            print("\n--- PARTICIPANTES ---")
            for numero, nome in sorted(participantes.items()):
                print(numero, "-", nome)

    elif escolha.lower() == "n":
        print("Voltando ao menu...")

    else:
        print("Opção inválida.")

def numero_disponivel():
    print("\n--- NÚMEROS DA RIFA ---")

    for numero in range(1, limite_numeros + 1):

        if numero in participantes:
            print(" X ", end="")   # número já escolhido
        else:
            print(f"{numero:2}", end=" ")

        if numero % 10 == 0:
            print()
    print()

def sortear():
    global resultado_sorteio

    if resultado_sorteio is not None:
        print("\nSorteio já realizado!")
        print("Número sorteado:", resultado_sorteio[0])
        print("Vencedor:", resultado_sorteio[1])
        return

    if not participantes:
        print("Nenhum participante na rifa.")
        return

    numero_sorteado = random.choice(list(participantes.keys()))
    vencedor = participantes[numero_sorteado]

    resultado_sorteio = (numero_sorteado, vencedor)

    print("\n--- RESULTADO DO SORTEIO ---")
    print("Número sorteado:", numero_sorteado)
    print("Vencedor:", vencedor)


while True:
    menu_main()
    opcao = input("Escolha uma Opção: ")

    if opcao == "1":
        print("Acessar / Criar uma rifa: ")
        area_admin()
    elif opcao == "2":
        print("Bem vindo, faça sua escolha e boa sorte! ")
        area_participante()
    elif opcao == "3":
        print("Até Breve")    
        break
    else:
        print("Digite uma escolha válida: 1,2 ou 3 ")
 

