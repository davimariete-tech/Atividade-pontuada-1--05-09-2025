
import os
os.system("cls")

A = float(input("Digite um número qualquer (pode ser decimal):\n"))
B = float(input("Digite um segundo número qualquer (pode ser decimal):\n"))
C = float(input("Digite um terceiro número qualquer (pode ser decimal):\n"))

S = A + B

print("")
if S < C:
    print(f"{A:.2F} + {B:.2F} = {S:.2F}, Onde {S:.2F} é menor que (<) {C:.2F} (O terceiro número cadastrado).")
elif S == C:
    print(f"{A:.2F} + {B:.2F} = {S:.2F}, Onde {S:.2F} é igual a (=) {C:.2F} (O terceiro número cadastrado).")
else:
    print(f"{A:.2F} + {B:.2F} = {S:.2F}, Onde {S:.2F} é maior que (>) {C:.2F} (O terceiro número cadastrado).")
print("")
