import os
os.system("cls")

print("""
      cores\tpreço
\tverde\tR$10,00
\tazul\tR$20,00
\tamarelo\tR$30,00
\tvermelho\tR$40,00

      
 """)

cor=input("Digite a cor que voce deseja:\n")
match cor:
    case "verde":
        print("O preço da cor verde é R$10,00")
    case "azul" :
        print("O preço da cor azul é R$20,00")
    case "amarelo" :
        print("O preço da cor amarelo é R$30,00")
    case "vermelho" :
        print("O preço da cor vermelho é R$40,00")
    case _:
        print("cor inválida")   