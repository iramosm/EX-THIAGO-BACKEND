total = 0

numero = int(input("Digite um número (0 para parar): "))

while numero != 0:
    total += numero  # soma ao total
    numero = int(input("Digite um número (0 para parar): "))

print("Total:", total)