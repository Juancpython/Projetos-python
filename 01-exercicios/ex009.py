n1 = float(input('Primeira nota do aluno: '))
n2 = float(input('Segunda nota do aluno: '))
m = (n1 + n2) / 2

print('A média entre {:.1f} e {:.1f} é igual a {:.1f}'.format(n1, n2, m))
print('=-'*20)

if m >= 6.0:
    print('Voce foi aprovado! ')
if m <= 5.9:
    print('Voce foi reprovado! ')

print('=-'*20)
