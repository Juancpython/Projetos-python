casa = float(input('valor da casa? R$'))
salario = float(input('Salario do comprador? R$'))
anos = int(input('Quantos anos de financiamento? '))
prestação = casa / (anos*12)
mínimo = salario * 30 / 100 #//salario vezes, 30 / 100 = a 30% //
print('Para pagar uma casa de R${:.2f} em {} anos'.format(casa, anos), end='')
print('a prestação por mes  sera de R${:.2f}'.format(prestação))
if prestação <= mínimo:
    print('emprestimo aprovado')
elif prestação > mínimo:
    print('emprestimo negado')