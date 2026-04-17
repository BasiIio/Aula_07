# vendas = []
# resposta = "N"

# while resposta != "S":
#     input("Deseja comprar algo: ")
#     vendas = input("Qual produto você quer comprar? ")

# print(vendas)

#-------------------

vendas = []

for i in range(3):
    valor = float(input("Informe a venda:"))
    vendas.append(valor)

print(f'\nVendas registradas{vendas}\n')

#

for v in vendas:
    if v > 1000:
        print(f'Vendas de R$: {v} - Meta atingida!\n')
    elif v >= 700 and v < 1000:
        print(f"Venda de R$ {v} - Meta mínima batidada!\n")
    else:
        print(f"Venda de R$ {v} - Não bateu  a meta!\n")

print("\nEncerrado")