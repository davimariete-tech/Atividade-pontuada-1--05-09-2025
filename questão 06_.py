import os
os.system("cls")

aln=input("nome do aluno:\n")
n1=float(input("digite um número qualquer:\n"))
n2=float(input("digite um segundo número qualquer:\n"))
 
média= (n1 + n2)/2

if média >= 6:
            print(f"Aluno: {aln} \nMédia: {média:.2f} \nStatus: PARABÉNS, Aprovado")
elif 4.1 <= média <= 5.9:
            print(f"Aluno: {aln} \nMédia: {média:.2f} \nStatus: Em Recuperação")
else:
            print(f"Aluno: {aln} \nMédia: {média:.2f} \nStatus: REPROVADO")     

