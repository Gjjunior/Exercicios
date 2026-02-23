cliente = {}
usuario = {}

print("Cadastro de Cliente:")
cliente['nome'] = input("Informe o nome do cliente: ")
cliente['idade'] = int(input("Informe a idade do cliente: "))
cliente['cidade'] = input("Informe a cidade do cliente: ")
cliente['telefone'] = input("Informe o telefone do cliente: ")

print("\nCadastro de Usuário:")
usuario['nome'] = input("Informe o nome de usuário: ")
usuario['senha'] = input("Informe a senha: ")

print("\nInformações do Cliente:")
for chave, valor in cliente.items():
    print(f"{chave.capitalize()}: {valor}")

print("\nDados Cadastrados do Usuário:")
for chave, valor in usuario.items():
    if chave == 'senha':
        print(f"{chave.capitalize()}: {'*' * len(valor)}")
    else:
        print(f"{chave.capitalize()}: {valor}")