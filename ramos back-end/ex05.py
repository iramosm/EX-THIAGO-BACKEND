limite = int(input("Digite o limite: "))
numero = 1
contagem = 0

while numero <= limite:
    if numero % 2 == 0:
        contagem += 1
    numero += 1

print(f"Quantidade de números pares de 1 até {limite}: {contagem}")