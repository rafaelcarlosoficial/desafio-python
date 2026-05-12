import os

# nomes = ['lucas', 'carol', 'jeff', 'douglas']
# numeros=[1,2,3,4,5,6]

# with open('nomes.txt', 'a', newline='') as arquivo:
#     for nome in nomes:
#         arquivo.write(nome + os.linesep)

fruits = ['mango', 'lemon', 'guava', 'watermelon', 'pineapple']
colors = ['blue', 'yellow', 'white', 'black', 'purple']
linguagens = ['PHP', 'JavaScript', 'phython', 'C#', 'c++']

with open('linguagens.txt', 'a', newline='') as arquivo:
    for linguagem in linguagens:
        arquivo.write(linguagem + os.linesep)


with open('frutas.txt', 'a', newline='') as arquivo:
    for color in colors:
        arquivo.write(color + os.linesep)

with open('frutas.txt', 'a', newline='') as arquivo:
    for fruit in fruits:
        arquivo.write(fruit + os.linesep)

with open('frutas.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha)

