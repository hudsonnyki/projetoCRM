def editar_cadastro (cadastro_clientes, nome_cliente):

    encontrado = False
    for cadastro in cadastro_clientes:
        if cadastro ['Nome'] == nome_cliente:
            encontrado = True
            print(cadastro)
            alteracao = int(input ("Escolha a alternativa. Quer alterar: 1. Nome; 2. Whatsapp; 3. Produto/Serviço: "))
            if alteracao == 1:
                novo_nome = input("Digite o novo nome: ")
                cadastro['Nome'] = novo_nome
                print("Nome alterado com sucesso!")
                print(cadastro)
            elif alteracao == 2:
                novo_numero = input("Digite novo número: ")               
                cadastro['Whatsapp'] = novo_numero
                print("Número alterado com sucesso!")
                print(cadastro)
            elif alteracao == 3:
                novo_produto = input("Digite novo produto: ")
                cadastro['Produto/Serviço'] = novo_produto
                print("Produto/Serviço alterado com sucesso!")
                print(cadastro)
            else:
                print ("Opção Inválida")
    if encontrado == False:
        print("Cliente não cadastrado!")
            
        