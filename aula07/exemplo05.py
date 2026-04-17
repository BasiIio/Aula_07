livros = []

for i in range (1):
    print(f"\n----- Livro {i+1} -----")

    livro = {}
    livro['titulo'] = input("Nome do livro: ")
    livro['autor'] = input("Nome do autor: ")
    livro['ano'] = int(input("Ano de publicação: "))
    livro['genero'] = input("Gênero do livro: ")
    livro['paginas'] = int(input("Número de páginas:"))

    livros.append(livro)
    print("Livro cadastrado")

# mostrando
print("\n---Livros a Partir de 2020---")
for l in livros:
    if l ['ano'] >= 2020:
        print(f'Nome do livro: {l['nome']}')
        print(f'Ano {l['ano']}')