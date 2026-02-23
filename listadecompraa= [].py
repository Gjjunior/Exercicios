lista_produtos = []

lista_produtos.append(input("Informe o produto:"))
lista_produtos.append(input("Informe o produto:"))
lista_produtos.append(input("Informe o produto:"))
lista_produtos.append(input("Informe o produto:"))
lista_produtos.append(input("Informe o produto:"))

print("A lista para compra é:", lista_produtos,"Agora adicione o preço dos produtos")

price = [float(input(f"Digite o preço do item : {lista_produtos[i]},  ")) for i in range(5)]
total = sum(price)
for lp,pr in zip(lista_produtos, price) :
   print(f"Lista 1: {lp} - {pr} o")
print("O valor total é de ",total)

novo_item = (input("Digite um novo produto: "))
removido = lista_produtos.pop(0)
adicionado = lista_produtos.insert(0,novo_item)
novo_preco = float(input(f"Digite o preço do produto {novo_item}: R$ "))
print("\nLista de produtos atualizada:", lista_produtos)
    
estoque = []
for i in range(4):
    produto = input(f"Informe o nome do produto {i+1}: ")
    quantidade = int(input(f"Informe a quantidade em estoque do produto {produto}: "))
    estoque.append([produto, quantidade])

print("\nLista de estoque:")
for i, item in enumerate(estoque):
    print(f"{i+1}. {item[0]}: {item[1]} unidades")

print(f"\nEstoque do primeiro produto: {estoque[0][0]} - {estoque[0][1]} unidades")

print(f"Estoque do último produto: {estoque[-1][0]} - {estoque[-1][1]} unidades")

print(f"Quantidade de produtos no estoque: {len(estoque)}")