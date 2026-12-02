def somar(n1, n2):
    return n1 + n2
def subtrair(n1, n2):
    return n1 - n2
def multiplicar(n1, n2):
    return n1 * n2
def dividir(n1, n2):
    if n2 == 0:
        return 'Não foi possível dividir por zero!'
    return n1 / n2

print('=-=-=-=-=-=-=- CALCULADORA PYTHON =-=-=-=-=-=-=-')
print('1 - somar')
print('2 - subitrair')
print('3 - multiplicar')
print('4 - dividir')

opcao = input('Escolha uma operação: ')

num1 = float(input('Informe um numero: '))
num2 = float(input('Informe outro numero: '))

if opcao == '1':
    resultado = somar(num1, num2)

elif opcao == '2':
    resultado = subtrair(num1, num2)

elif opcao == '3':
    resultado = multiplicar(num1, num2)
elif opcao == '4':
    resultado = dividir(num1, num2)
else:
    resultado = 'Opção invalida'

print('Resultado: ',resultado)
print('=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=')
