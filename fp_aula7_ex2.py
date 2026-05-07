filmes = ['João e maria', 'Maria filha de seu filho', 'star wars','vingadores', 'crepusculo']

print(filmes)
print(filmes[2])

filmes[3] = 'vingadores'
print(filmes)

#append inclui dados na lista

filmes.insert(2,'vingadores')
print(filmes)

#listar em ordem alfabetica

filmes.sort()
print(filmes)

print(*filmes, sep=' ')