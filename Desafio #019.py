from random import choice

# Lista dos nomes dos alunos
alunos = input ('Digite o nome do primeiro aluno: ')
aluno_a = input ('Digite o nome do segundo aluno: ')
aluno_b = input ('Digite o número do terceiro aluno: ')
aluno_c = input ('Digite o número do quarto aluno: ')
alunos_todos = [aluno_c, aluno_b, aluno_a, alunos]
aluno_sorteado = choice(alunos_todos)
print('O aluno sorteado para apagar a lousa foi: {}'.format(aluno_sorteado))



