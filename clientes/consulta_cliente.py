
def consulta_cliente (cadastro_cliente, nome_cliente):
    encontrado = False
    for cadastro in cadastro_cliente:
        if cadastro['Nome'] == nome_cliente:
            encontrado = True
            print(cadastro)
    if encontrado == False:
        print("Cliente não cadastrado")
        