
import os
os.system("cls")

A = int(input("Digite o primeiro número:\n"))
B = int(input("Digite o segundo número:\n"))

if A == B:
    C = A + B
    print(f"{A} + {B} = {C}")
else:
    C = A * B
    print(f"{A} x {B} = {C}")