import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("Tente adivinhar o número entre 1 e 100!")

while True:
    palpite = int(input("Digite o seu palpite: "))
    tentativas += 1
    
    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break
    elif palpite < numero_secreto:
        print("O número secreto é MAIOR. Tente novamente!")
    else:
        print("O número secreto é MENOR. Tente novamente!")