contador = 0 
dicionario = {}
elegiveis = 0 
while contador < 10: 
    nome = input("Escreva o nome do cliente:\n-> ")
    idade = int(input("Digite a idade do cliente:\n-> "))
    
    if idade >= 18: 
        dicionario[nome] = idade
        elegiveis += 1
        print(f"\n{nome} é maior de 18")
    if idade < 18: 
        print(f"\n{nome} não é maior de 18")
        
    contador += 1 

print("\n",dicionario, "\nQuantidade: ",elegiveis,"\n")