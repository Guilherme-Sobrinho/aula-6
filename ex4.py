soma = 0 

while True: 
    usuario = int(input("Digite um número: "))
    soma += usuario
    if usuario == 0: 
        break

print(soma)