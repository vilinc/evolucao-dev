'''
# Problema 01:
# Crie um programa que receba três valores e exiba qual é o maior deles.

primeiro_valor = int(input('Digite o 1º valor: '))
segundo_valor = int(input('Digite o 2º valor: '))
terceiro_valor = int(input('Digite o 3º valor: '))

if primeiro_valor > segundo_valor and primeiro_valor > terceiro_valor:
    print('O 1º valor é maior')
elif segundo_valor > primeiro_valor and segundo_valor > terceiro_valor:
    print('O 2º valor é maior')
else:
    print('O 3º valor é maior')

# Problema 02:
# Crie um programa que receba três valores e exiba qual é o menor deles.

primeiro_valor = int(input('Digite o primeiro valor: '))
segundo_valor = int(input('Digite o segundo valor: '))
terceiro_valor = int(input('Digite o terceiro valor: '))

if primeiro_valor < segundo_valor and primeiro_valor < terceiro_valor:
    print('O primeiro valor é menor')
elif segundo_valor < primeiro_valor and segundo_valor < terceiro_valor:
    print('O segundo valor é menor')
else:
    print('O terceiro valor é menor')
'''

# Problema 03:
# Crie um programa que receba três valores e exiba:
# - o maior valor;
# - o menor valor.

primeiro_valor = int(input('Digite o primeiro valor: '))
segundo_valor = int(input('Digite o segundo valor: '))
terceiro_valor = int(input('Digite o terceiro valor: '))

if primeiro_valor < segundo_valor and primeiro_valor < terceiro_valor:
    print('O primeiro valor é menor')
elif segundo_valor < primeiro_valor and segundo_valor < terceiro_valor:
    print('O segundo valor é menor')
else: 
    print('O terceiro valor é menor')

if primeiro_valor > segundo_valor and primeiro_valor > terceiro_valor:
    print('O primeiro valor é maior')
elif segundo_valor > primeiro_valor and segundo_valor > terceiro_valor:
    print('O segundo valor é maior')
else: 
    print('O terceiro valor é maior')

if primeiro_valor == segundo_valor and primeiro_valor == terceiro_valor:
    print('Todos os valores são iguais')
elif primeiro_valor == segundo_valor:
    print('O primeiro e o segundo valor são iguais')
elif segundo_valor == terceiro_valor:
    print('O segundo e o terceiro valor são iguais')
elif terceiro_valor == primeiro_valor: 
    print('O terceiro e o primeiro valor são iguais')
