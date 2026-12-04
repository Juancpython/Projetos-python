real = float(input('Quantos reais deseja converter: R$'))
dolar = real / 5.69
euro = real / 6.15
libra = real / 7.38
print('==='*10)

print('O valor convertido de R${}: \nUS${:.2f} \nEU${:.2f} \nGB${:.2f}'.format(real, dolar, euro, libra))

print('==='*10)
