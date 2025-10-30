# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.

produtos=[]
precos=[]
for i in range(5):
   produto= (input('Digite o produto: '))
   preco= (float(input('Digite o seu valor:')))
   produtos.append(produto)
   precos.append(preco)
for produto in produtos:
   print(f"Produto:{produto}")
somatotal=sum(precos)
print(f'O valor total dos produtos é:{somatotal:.2f}')