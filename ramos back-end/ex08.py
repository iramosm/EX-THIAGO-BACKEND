palavra = input("Digite uma palavra: ")
vogais = "aeiouAEIOU"
contagem = 0
i = 0

while i < len(palavra):
    if palavra[i] in vogais:
        contagem += 1
    i += 1

print(f"A palavra '{palavra}' tem {contagem} vogal(is).")