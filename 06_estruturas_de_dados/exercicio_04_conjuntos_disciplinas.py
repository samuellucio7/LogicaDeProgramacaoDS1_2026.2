"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:
alunos_banco = set ()
aluno_web = set ()

for i in range (3):
    alunos_web = {input("digite seu nome")}
    print("alunos matrículados no curso web")
for i in range (3):
    alunos_banco = {input("digite seu nome")}
    print("alunos matrículados no curso banco")


intersecao = alunos_banco & alunos_web

print("Alunos nas duas turmas ao mesmo tempo:", intersecao)