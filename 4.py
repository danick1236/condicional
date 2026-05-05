numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
numero3 = float(input("Digite o terceiro número: "))

if numero1 >= numero2 and numero1 >= numero3:
    print(f"{numero1} é o maior número.")

elif numero2 >= numero1 and numero2 >= numero3:
    print(f"{numero2} é o maior número.")

else:
    print(f"{numero3} é o maior número.")