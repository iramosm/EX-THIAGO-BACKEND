import random

secreto = random.randint(1, 100)
tentativas = 0
acertou = False

while not acertou:
    palpite = int(input("Digite seu palpite (1 a 100): "))
    tentativas += 1

    if palpite < secreto:
        print("Muito baixo! Tente um número maior.")
    elif palpite > secreto:
        print("Muito alto! Tente um número menor.")
    else:
        acertou = True
        print(f"Parabéns! Você acertou em {tentativas} tentativa(s)!")