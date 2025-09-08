import os
os.system("cls")

print("""1)-(A) + (B) = 
2)-(A) - (B) =
3)-(A) * (B) =
4)-(A) / (B) = 
""")

op=int(input("escolha uma das opções acima (1, 2, 3 ou 4):\n"))
A=int(input("Digite um número inteiro:\n"))
B=int(input("digite um numero interio:\n"))
match op:
    case 1:
        if op == 1: 
            S = A + B
            print(f"{A} + {B} = {S}")
    case 2:
        if op==2:
            S = A - B
            print(f"{A} - {B} = {S}")
    case 3:
        if op==3:
            S = A * B
            print(f"{A} * {B} = {S}")
    case 4:
        if op == 4:
            if B == 0:
                print("Erro: Divisão por zero não é permitida.")
            else:
                S = A / B
                print(f"{A} / {B} = {S:.2f}")
    case _:
        print("operação inválida")
        