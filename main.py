import random

regras = {
    'pedra' : 'tesoura',
    'tesoura' : 'papel',
    'papel' : 'pedra'
}

pts_usuario = 0
pts_computador = 0

print('---PEDRA, PAPEL OU TESOURA---')

while pts_usuario < 2 and pts_computador < 2:
    usuario = input('Escolha entre pedra, papel ou tesoura: ')

    computador = random.choice(list(regras.keys()))
    print(f'O computador escolheu {computador}')

    if usuario == computador:
        print('A rodada empatou!')

    elif regras[usuario] == computador:
        print('Você ganhou essa rodada!')
        pts_usuario += 1
    else:
        print('O computador ganhou essa rodada!')
        pts_computador += 1

if pts_usuario > pts_computador:
    print('Parabens, você ganhou a melhor de 3!!!!')

else:
    print('HAHAHAHAHA VOCÊ PERDEU BOBOCA!!!!!')