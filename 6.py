idade = int(input("Digite sua idade: "))

if idade >= 1 and idade <= 19:
    print("Você é um jovem!")

elif idade >= 20 and idade <= 59:
    print("Você é um adulto!")

else:
    print("Você é um idoso.")