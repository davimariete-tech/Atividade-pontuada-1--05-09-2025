import os
os.system("cls")

rm=float(input("Digite a sua renda mensal:\n"))
ve=float(input("Digite o valor do empréstimo:\n"))
np= int(input("Digite em quantos meses você pretende pagar:\n"))

vp=ve/np

if vp>(rm*0.3):
    print("Empréstimo não concedido")
else:
    print(f"olá sua renda mensal é de: {rm}\nvalor total do emprestimo:{ve}\no seu número de prestação é de: {np}\nO VALOR DA SUA PRESTAÇÃO É DE: {vp:.2f}")

    
