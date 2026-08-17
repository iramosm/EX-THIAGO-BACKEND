saldo = float(input("Digite o saldo inicial: R$ "))

while saldo > 0:
    print(f"Saldo atual: R$ {saldo:.2f}")
    saque = float(input("Digite o valor do saque: R$ "))

    if saque <= 0:
        print("Valor inválido! Digite um valor maior que zero.")
    elif saque > saldo:
        print("Saldo insuficiente!")
    else:
        saldo -= saque
        print(f"Saque de R$ {saque:.2f} realizado.")

print(f"\nSaldo final: R$ {saldo:.2f}")
print("Conta encerrada.")