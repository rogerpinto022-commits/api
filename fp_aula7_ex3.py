#criar lista de 10 alunos em que 2 alunos desistiram do curso e colocar em ordem alfabetica.


alunos = ['João', 'maria','almir','bernardo','emilio', 'daniel', 'fernando', 'cristiano', 'geraldo', 'gnaldo','henrique', 'irlei']

print(alunos)
print(alunos[2])

alunos[2] = 'carlos' \
''
print(alunos)

del [alunos[0], alunos[6]]
#append inclui dados na lista

print(alunos)

#listar em ordem alfabetica

alunos.sort()
print(alunos)

print(*alunos, sep=' ')