# Condicionais - if elif else

'''primeiro caso
 E ae Jonathan, bora dar uma saida hoje?
 Se eu terminar meu trabalho aqui eu consigo.
'''

trabalho_terminado = False
if trabalho_terminado == True:
    print('Bora!')
else:
    print('não posso sair')

'''syntaxe
if condicao:
    # código se verdadeiro
else:
    # código em qualquer outro caso
'''

'''segundo caso
Ei, você consegue me ajudar a mover essas caixas lá para fora hoje a tarde?

Se eu estiver livre, sim. Mas se não der pede meu irmão para te ajudar
'''

estou_livre = False
if estou_livre == True:
    print('ok, bora mover as caixas!')
else:
    print('Pede ajuda pro meu irmão')

# Como lidar com mais que 2 condições?

'''
eu cheguei atrasado na aula. Ainda posso entrar?

Se for a primeira ou segunda vez que você chega atrasado, pode sim.
Mas se for a terceia vez, você será suspenso.
'''

atrasos = int(input('Quantas faltas você tem? '))
if atrasos >= 3:
    print('você está suspenso!')
elif atrasos == 2:
    print('mais uma falta e está suspenso!')
elif atrasos == 1:
    print('mais duas faltas e estará suspenso')
else:
    print('pode entrar')

#Sempre que eu rodo um bloco if, qualquer uma das condições for verdadeira
# não irá executar os outros blocos abaixo da condição que foi verdadeir
# então é sempre interessante colocar o caso mais comum primeiro para que economize memoria no codigo
# sempre que eu quero comparar mais que uma situacao, inicialmente usa o if e depois o elif para qualquer outra condição
# e deve sempre finalizar com else para qualquer outro cenario dentro das condicoes

# Problema:
# Crie um programa que recebe dois valores e exibe qual é o maior entre ele.

'''

Método 5Q's para montar um algoritmo:

Analise criticamente o problema e descruba:
(Tente explicar este problema para você mesmo em voz alta e peça mais
informações/investigue mais até você compreender completamente o problema.)

1. Quais são os dados de entrada necessários?
- o primeiro valor
- o segundo valor

2. O que devo fazer com estes dados?
- comparar qual é o maior entre eles

3. Quais são as restrições deste problema?
- Preciso ter um primeiro valor
- Preciso ter um segundo valor

4. Qual é o resultado esperado?
- Exibir o maior valor na tela

5. Qual é a sequencia de passos a ser feita para chegar ao resultado esperado?
(pseudocódigo)
receber primeiro valor
receber segundo valor
comparar se o primeiro valor é maior que o segundo valor
se for, exibir "primeiro valor é maior""
caso contrário, exibir segundo valor é maior
'''
primeiro_valor = int(input('Digite o 1º valor: '))
segundo_valor = int(input('Digite o 2º valor: '))

if primeiro_valor > segundo_valor:
    print('O 1º valor é maior')
elif primeiro_valor == segundo_valor:
    print('Os dois valores são iguais')
else:
    print('O 2º valor é maior')