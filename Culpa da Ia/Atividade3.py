import os
from dataclasses import dataclass

os.system("cls")

@dataclass
class Prisioneiro():
    nome: str
    idade: int
    identificacao: int
    infracao: str
    tempo_condenacao: int

def dados(self):
    print(f'Nª de identificação: {self.identificacao}\nNome: {self.nome} Idade {self.idade}')
    print(f'Motivo da condenação: {self.infracao}\nTempo da condenação: {self.tempo_condenacao}')

cad_prisioneiro = []
def salvar_no_arquivo(cad_prisioneiro: Prisioneiro):
    #with open

while True:
    print(''' --- Sistema peniteciario ---
    1 - Cadastrar condenado
    2 - Examinar cadastro
    3 - Sair
    
        ''')
    
    opcao =  int(input('Selecione a opção desejada: '))

    match opcao:
        case 1:
            os.system("cls")
            print(' -- Cadastar condenado -- ')
            cad_prisioneiro = Prisioneiro(
                nome = input('Nome: '),
                idade = input('Idade: '),
                identificacao = int(input('Identificação: ')),
                infracao = input('Infração: '),
                tempo_condenacao = int(input('Tempo da condenação: '))
            )

        