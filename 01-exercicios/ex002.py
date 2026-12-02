nome = str(input('Qual é o seu nome? '))
if nome == 'Juan Costa':
    print('Que nome bonito')
elif nome == 'Jeremias' or nome == 'jessica' or nome == 'Biatriz':
    print('Seu nome é bem popular')
elif nome in 'Juan Silva':
    print('Belo nome')
#//Else nao influencia no codigo da para usar só elif//
else:
    print('Seu nome é bem comun,')
print('Tenha um bom dia, {}!'.format(nome))
