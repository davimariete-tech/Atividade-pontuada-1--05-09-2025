
import os
os.system("cls")

nome = str(input("Digite o seu nome:\n"))
sexo = str(input("Digite o seu sexo (masculino/feminino ou m/s):\n"))
civil = str(input("Digite o seu estado civil (casado/a - solteiro/a ou c - s)\n"))


if sexo == "Masculino" or sexo == "M"and civil == "Casado" or civil == "C":
    p = int(input("Digite quanto tempo está Casado (em anos):\n"))
    print("")
    print(f"Olá, {nome} \nSexo: Masculino \nEstado civil: Casado a {p} anos")
elif sexo == "Masculino" or sexo == "M"and civil == "Solteiro" or civil == "S":
    print("")
    print(f"Olá, {nome} \nSexo: Masculino \nEstado civil: Solteiro")
elif sexo == "Feminino" or sexo == "F" and civil == "Casada" or civil == "C":
    p = int(input("Digite quanto tempo está Casada (em anos):\n"))
    print("")
    print(f"Olá, {nome}\nSexo: Feminino \nEstado civil: Casada a {p} anos.")
else:
    print("")
    print(f"Olá, {nome}\nSexo: Feminino \nEstado civil: Solteira.") 
    
