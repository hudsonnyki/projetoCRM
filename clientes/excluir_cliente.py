def excluir_cliente(cadastro_cliente, nome_cliente):

    encontrado = False
    for cadastro in cadastro_cliente:
        if cadastro ['Nome'] == nome_cliente:
            encontrado = True
            confirmacao = input("Certeza que deseja excluir? SIM ou NÃO:  ").upper()
            if confirmacao == "SIM":
                cadastro_cliente.remove(cadastro)
                print(f"Cliente {nome_cliente} excluído!")
                break
            elif confirmacao == "NÃO":
                break
            else:
                print("Opção Inválida!")

    if encontrado == False:
        print("Cliente não cadastrado!")



        