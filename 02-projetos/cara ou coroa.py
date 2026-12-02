from random import randint
from time import sleep
itens = ('Cara', 'Coroa')
computador = randint(0,1)
print('''CARA OU COROA
[ 0 ] Cara
[ 1 ] Coroa''')
jogador = int(input('Qual a sua escolha: '))
print('JOGANDO...')
sleep(1)
print('A...')
sleep(1)
print('MOEDA')
print('-==-' * 11)
print('Caiu {}'.format(itens[computador]))
print('Jogador escolheu {}'.format(itens[jogador]))
if computador == 0:
    if jogador == 0:
        print('Jogador VENCEU')
    elif  jogador == 1:
        print('Jogador PERDEU')
if computador == 1:
    if jogador == 0:
        print('Jogador PERDEU')
    elif jogador == 1:
        print('Jogador VENCEU')
print('-==' * 11)
sleep(1)
print('OBRIGADO POR JOGAR!')
