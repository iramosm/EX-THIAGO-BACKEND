valor = float(input("Digite o valor do saque: R$ "))

notas_50 = 0

while valor >= 50:
    notas_50 += 1
    valor -= 50

print(f"Notas de R$ 50: {notas_50}")
print(f"Valor restante: R$ {valor:.2f}")