alt = float(input('Digite a altura da parede: '))
larg = float(input('Digite a largura da parede: '))
área = alt * larg
tinta= área / 2

print('Sua parede tem a dimensao de {}x{} e sua área é de {}m². '.format(alt, larg, área))
print('Para pintar essa parede voce precisará de {}l de tinta.'.format(tinta))
