"""
EXERCÍCIO 01: Lista de Monitores
Disciplina: Lógica de Programação com Python

ENUNCIADO:
1. Crie uma lista com o primeiro monitor: "Ryan Mesquita Damasceno".
2. Adicione 2 novos monitores com .append().
3. Demonstre a mutabilidade alterando o nome na posição 0.
4. Imprima a lista final.
"""

# TODO: Desenvolva o algoritmo abaixo:

monitores=["Ryan Mesquita Damasceno",]

monitores.append(input("digite o nome do nome monitor: "))
monitores.append(input("digite o nome do nome monitor: "))
monitores[0]="Ryan Mesquita Damasceno"
print("lista de monitores: ",monitores)
