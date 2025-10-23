import random

num_aleatorio = random.randint(1,1000)

adiv_numero = int(input('Adivinhe o numero \nAdivinhe o numero: '))
tentativas = 0

while adiv_numero != num_aleatorio:
    if adiv_numero > num_aleatorio:
        print('O número é menor!')
        adiv_numero = int(input('Tente novamente \nAdivinhe aqui: '))

    elif adiv_numero < num_aleatorio:
        print('O número é maior ')
        adiv_numero = int(input('Tente novamente \nAdivinhe aqui: '))

    
    else:
        print('Isto não é um número, \nTente Novamente')
        break



print(f'O número esta correto! O número era {num_aleatorio}')
print(f'Você acertou o numero em {tentativas}')
       
