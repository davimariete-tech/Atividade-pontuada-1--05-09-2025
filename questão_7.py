import os
os.system("cls")

pro=input("digite o nome do produto:\n")
quant=int(input("digite a quantidade comprada:\n"))
p=float(input("digite o preço unitário do produto:\n"))

if  quant <= 5:
            total=quant * p
            vp=total - (total*0.02)
            print(f"produto {pro}, quantidade comprado {quant} \n * preço unitário {p:.2f}\nvalor a pagar {vp}" )

elif quant > 5 and quant<=10:
            total=quant * p
            vp=total - (total*0.03)
            print(f"produto {pro}, quantidade comprado {quant} \n * preço unitário {p:.2f}\nvalor a pagar {vp}" )
else:
            total=quant * p
            vp=total - (total*0.05)
            print(f"produto {pro}, quantidade comprado {quant} \n * preço unitário {p:.2f}\nvalor a pagar {vp}" )
