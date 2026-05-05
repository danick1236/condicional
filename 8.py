login = input("Digite o seu usuário: ")
senha = input("Digite a sua senha: ")

if login == "admin" and senha == "1234":
    print("Login realizado com sucesso! Redirecionando...")

elif login != "admin" and senha == "1234":
    print("O usuário inserido está incorreto.")

elif login == "admin" and senha != "1234":
    print("A senha inserida está incorreta.")

else:
    print("Os dados inseridos estão incorretos.")