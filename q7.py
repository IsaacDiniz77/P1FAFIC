# numero = 0
# temnumerodivisivel = 'N'
# while numero >= 0:
#     numero = int(input('Numero: '))
#     if numero % 10 == 0:
#         temnumerodivisivel = 'S'
# if temnumerodivisivel == 'S':
#     print('Existe multiplo de 10 nesse conjunto')
# else:
#     print('Não existe mutiplo de 10 nesse conjunto')

numero = 0
temnumerodivisivel = False
while numero >= 0:
    numero = int(input('Numero: '))
    if numero % 10 == 0:
        temnumerodivisivel = True
    
if temnumerodivisivel:
    print('Existe multiplo de 10 nesse conjunto')
else:
    print('Não existe mutiplo de 10 nesse conjunto')