from clientes.cadastro import cadastrar_clientes
from clientes.consulta_cliente import consulta_cliente

clientes = []

while True:
    print(("Menu Principal.").center(40))
    print("Digite o número correspondente.")
    opcao_menu = int(input(" 1. Cadastrar Cliente \n 2. Consultar Cliente \n 3. Listar Clientes \n 4. Sair \n"))

    if opcao_menu == 1:

        continuar = "S"

        while continuar == "S":
            resultado = cadastrar_clientes(
                nome = input('Nome: '),
                whatsapp = input('Whatsapp: '),
                produto_servico = input('Produto/Serviço: ')
            )
            clientes.append(resultado)
            continuar = input("Deseja adicionar outro cliente? Responda: S (sim) ou N (não) ").upper()

    elif opcao_menu == 2:
        nome = input("Digite o nome do cliente para consultar: ")
        consulta_cliente(clientes, nome)

    elif opcao_menu == 3:
        print(("\n CLIENTES CADASTRADOS").center(40) )
        for clientes_cadastrados in clientes:
            print(f"Nome: {clientes_cadastrados['Nome']}")
            print(f"Whatsapp: {clientes_cadastrados['Whatsapp']}")
            print(f"Produto/Serviço: {clientes_cadastrados['Produto/Serviço']}")
            print("-----------------------------")

    elif opcao_menu == 4:
        print("Encerrando...")
        break

    else:
        print ("Opção Inválida")



    


