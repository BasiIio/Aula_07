list_produtos = ['Notebooks','Mouse','Teclado','Monitor']

for p in list_produtos:
    print(p)

list_produtos[0] = 'PC'
print(f'Altera o primeiro elemento {list_produtos}')


list_produtos.append('WebCam')
print(f'Produto adicionado {list_produtos}')

list_produtos.remove('Monitor')
list_produtos.pop() # Remove o último

del list_produtos[0]

print(f'Produto removido {list_produtos}')
print(list_produtos)
