import os
os.system("cls")

print("""
        combustível\tquantidade vendida\tdesconto por litro
\tÁlcool\taté 25 litros\t10%
\tÁlcool\tacima de 25 litros\t20%
\tGasolina\taté 25 litros\t15%
\tGasolina\tacima de 25 litros\t30%      
      """)
print("""
      1-A-Álcool
      2-G-Gasolina
      
      
      """)

TP=input("INFORME O TIPO DE COMBUSTÍVEL (A OU G):\n")
n1=float(input("Digite o número de litros vendidos:\n"))
pg=6.59
pa=3.79
if TP=="A" or TP=="a":
    if n1<=25:
        d=pa*0.1
        vp=pa-d
        T=n1*vp
        print(f"Você comprou {n1} litros de álcool o valor é de {T:.2f} R$")
    else:
        d=pa*0.2
        vp=pa-d
        T=n1*vp
        print(f"Você comprou {n1} litros de álcool o valor é de {T:.2f} R$")
elif TP=="G" or TP=="g":
    if n1<=25:
        d=pg*0.15
        vp=pg-d
        T=n1*vp
        print(f"Você comprou {n1} litros de gasolina o valor é de {T:.2f} R$")
    else:
        d=pg*0.3
        vp=pg-d
        T=n1*vp
        print(f"Você comprou {n1} litros de gasolina o valor é de {T:.2f} R$")
else:
    print("Opção inválida")