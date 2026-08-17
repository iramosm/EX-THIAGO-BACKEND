soma = 0
quantidade = 0

nota = float(input("Digite uma nota (0 a 10): "))

while 0 <= nota <= 10:
    soma += nota
    quantidade += 1
    nota = float(input("Digite uma nota (0 a 10): "))

if quantidade > 0:
    media = soma / quantidade
    print(f"\nNotas digitadas: {quantidade}")
    print(f"Média da turma: {media:.2f}")
else:
    print("Nenhuma nota válida foi digitada.")

print("Programa encerrado.")