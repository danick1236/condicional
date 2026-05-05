salario = float(input("Digite seu salário: "))

if salario > 5000:
    print(f"Você receberá R${salario * 0.9:.2f} esse mês.")

else:
    print(f"Você receberá R${salario * 0.95:.2f} esse mês.")