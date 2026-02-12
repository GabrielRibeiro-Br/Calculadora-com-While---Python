'Calculadora com o While'

while True:
    num1 = input('Digite o primeiro número: ')
    num2 = input('Digite o segundo número: ')
    operacao = input('Digite a operação(1 - Adição / 2 - subtração / 3 - Divisão): ')

    num1Float = float(num1)
    num2Float = float(num2)
    operaFloat = float(operacao)
    
    if operaFloat == 1:
        print("Esse é o resultado: ",num1Float + num2Float)
    elif operaFloat == 2:
        print("Esse é o resultado: ",num1Float - num2Float)
    elif operaFloat == 3:
        print("Esse é o resultado: ",num1Float * num2Float)
    else:
        print("Você não digitou números suficientes para essa operação")
    
    sair = input("Você deseja [s]air ou [n]ão? ").lower()
    if sair == 's':
        break
    elif sair == 'n':
        continue
    else:
        break
       
print("Você saiu")
     