
import os
os.system("cls")

print("""
Fruta:\t\tAté 5kg:\t\tAcima de 5kg:
Morango\t\t2.50 R$/kg\t\t2.20 R$/kg
Maçã\t\t1.80 R$/kg\t\t1.50 R$/kg
""")
pmo1 = 2.50
pmo2 = 2.20

pma1 = 1.80
pma2 = 1.50

mor=int(input("Quantos kg de morango ?\n"))
ma=int(input("Quantos kg de maçã ?\n"))

k = mor + ma

if k > 5:
    T = float((mor * pmo2) + (ma * pma2))
    if mor>0 and ma==0:
        print(f"Você comprou {mor} kg de morangos o valor é de {T:.2f} R$")
    elif mor == 0 and ma > 0:
        print(f"Você comprou {ma} kg de maçãs o valor é de {T:.2f} R$")
    else:
        print(f"Você comprou {mor} kg de morangos e {ma} kg de maçãs o valor é de {T:.2f} R$")
    print("")
    if T>15.00 or k> 10:    
        T2 = T - (T*0.1)
        print(f"O total a pagar é: {T2:.2f} R$")
    else:
        print(f"O total a pagar é de {T:.2f} R$")
else:
    T3 = float((mor * pmo1) + (ma * pma1))
    if mor>0 and ma==0:
        print(f"Você comprou {mor} kg de morangos o valor é {T3:.2f} R$")
    elif mor==0 and  ma>0:
        print(f"Você comprou {ma} kg de maçãs o valor é {T3:.2f} R$")
    else:
        print(f"Você comprou {mor} kg de morangos e {ma} kg de maçãs o valor é de {T3:.2f} R$")
    print("")
    print("O valor a pagar é de {T3:.2f} R$")
