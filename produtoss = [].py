produtos = []

while True:
    nome = input("Informe o nome do produto: ")
    preco = float(input("Informe o preço do produto: R$ "))
    quantidade = int(input("Informe a quantidade do produto: "))

    produto = (nome, preco)
    estoque = {'quantidade': quantidade}

    produtos.append({'produto': produto, 'estoque': estoque})

    opcao = input("Deseja adicionar mais produtos? (s/n): ")
    if opcao.lower() != 's':
        break

print("\nProdutos Cadastrados:")
for i, produto in enumerate(produtos):
    print(f"Produto {i+1}:")
    print(f"Nome: {produto['produto'][0]}")
    print(f"Preço: R$ {produto['produto'][1]:.2f}")
    print(f"Quantidade: {produto['estoque']['quantidade']}")
    print()