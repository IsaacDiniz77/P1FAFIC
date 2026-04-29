# comeco = input('Deseja começar? (S/N)').upper()

# while comeco == ('S')
#     print('estou em loop')

# contadordevoltas = 1
# while contadordevoltas <= 4:
#     print('Carros estão correndo.')
#     print('numero da volta: ', contadordevoltas)
#     contadordevoltas = contadordevoltas + 1

# contador = 1
# while contador <= 10:
#     print('numero: ', contador)
#     contador = contador + 1

# contador = 10
# while contador >= 1:
#     print('numero: ', (contador), end = ' ')
#     contador -= 1

# qtdnumero = int(input('Digite a quatidade de numeros: '))
# soma = 0
# while qtdnumero > 0:
#     numero = int(input('Digite o numero: '))
#     soma += numero
#     qtdnumero -= 1
# print('Soma', soma)





# codigo bugado

# qtdnumero = int(input('Digite a quatidade de numeros: '))
# resultado = 0
# while qtdnumero > 0:
#     numero = int(input('Digite o numero: '))
#     operação = input('Digite a operação que quer entre (+ / -): ')

#     if operação == '+':
#          resultado += numero

#     elif operação == '-':
#         resultado -= numero
    
#     qtdnumero -= 1

# print('operação', numero)

homen = 0
mulher = 0
entrada = input('Deseja entrar na balada? (S | N): ')

while entrada == 'S':
    idade18 = int(input('Quantos anos você tem?: '))
    sexo = input('Digite seu sexo (M - Masculino | F - Femenino): ').upper()

    if idade18 >= 18:
        print('Você é permitido a entrada')

    elif idade18 < 18:
        print('Você é de menor boy, ralaa')

     if sexo == 'M':
        homem += 1
     elif sexo == 'F':
        mulher += 1

    entrada = input('Deseja entrar na balada? (S | N): ').upper()

print(f'homens: {homen}')
print(f'mulheres: {mulher}')
print(f'pessoas: {homen + mulher}')