senha_correta = "python123"
tentativas = 0

while tentativas < 3:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == senha_correta:
        print("Acesso liberado!")
        break
    else:
        restantes = 3 - tentativas
        if restantes > 0:
            print(f"Senha errada! Você tem {restantes} tentativa(s) restante(s).")

if tentativas == 3 and senha != senha_correta:
    print("Acesso negado! Tentativas esgotadas.")