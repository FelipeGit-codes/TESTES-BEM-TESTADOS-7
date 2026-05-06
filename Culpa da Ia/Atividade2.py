import os
from dataclasses import dataclass

os.system("cls")

# Definindo uma classe.
@dataclass
class Livros:
    nome: str
    autor: int
    categoria: str
    preco: float

    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Autor: {self.autor}')
        print(f'Categoria: {self.categoria}')
        print(f'Preço: {self.preco}')

lista_livros = []

print('= Solicitando dados do leitor =')
print("="*30)
livros =  Livros(
    nome = input('Digite o seu nome: '),
    autor = input('Digite o nome do autor: '),
    categoria = input('Digite a categoria do livro: '),
    preco = int(input('Digite o preço do livro: '))
)
print("="*30)
lista_livros.append(livros)

print('= Salvando dados =')
with open('seleção_livros.csv', 'a', encoding='utf-8') as arquivo:
    for livros in lista_livros:
        arquivo.write(f'{livros.nome}, {livros.autor}, {livros.categoria}, {livros.preco}\n')
    print('Salvo com sucesso!\n')

categoria_livros = []
with open('seleção_livros.csv' , 'r') as dados:
    for linha in dados:
        nome, autor, categoria, preco = linha.strip().split(',')
        lista_livros.append(Livros(
            nome = nome,
            autor = autor,
            categoria = categoria,
            preco = preco
        ))

print('\n= Exibindo dados =')
print("="*30)
livros.mostrar_dados()
print("="*30)

print("--- SISTEMA DE CADASTRO DE LIVROS ---")
print("1. Adicionar livro")
print("2. Listar livros")
print("3. Sair")
print("= Solicitando dados =")

opcao = input("Escolha uma opção: ")
if opcao == "1":
    print("\n= Adicionando livro =")
    opcao_adicionar = "S"
    while opcao_adicionar.upper() == "S":
        livros = Livros(
            nome = input("Digite o nome do livro: "),
            autor = input("Digite o autor do livro: "),
            categoria = input("Digite a categoria do livro: "),
            preco = float(input("Digite o preço do livro: "))
        )
        print("")
        lista_livros.append(livros)
        opcao_adicionar = input("Deseja adicionar outro livro? (S/N): ")

elif opcao == "2":
    print("\n= Listando livros =")
    for livro in lista_livros:
        Livros.mostrar_dados(livros)
elif opcao == "3":
    print("\n= Sair/s =")
else:
    print("\n= Opção inválida =")
    
    print("")
    lista_livros.append(lista_livros)

print("\n= Exibindo dados =")
for livro in lista_livros:
    Livros.mostrar_dados(livro)
print("\n= Salvando dados =")
with open("catalogo_livros.csv", "a", encoding="utf-8") as arquivo_livros:
    for livro in lista_livros:
        arquivo_livros.write(f"Nome: {livros.nome}, Autor: {livros.autor}, Categoria: {livros.categoria}\n")
    print("\n= Dados salvos com sucesso! =\n")
print(" --- FIM DO CADASTRO --- ")
