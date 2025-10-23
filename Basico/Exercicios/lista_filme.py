print('Adicione tres filmes a sua playlist: ')
cont = 1

lista = []
while cont <= 3:
    filme = input(f'Digite o nome do {cont}º Filme: ')
    cont += 1

    lista.append(filme)

print(f'Os filmes adicionados a sua playlis foram: \n{lista}')





