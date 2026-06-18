#Teniendo 2 numeros realicas las operaciones: suma,resta,multiplicacion y division segun determine el usuario
num1=int(input("Digite el numero1: "))
num2=int(input("Digite el numero2: "))
op=input("Digite +, -, *, o /")
resultado=0
 
if(op == "+"):
    resultado = num1 + num2
    print("El resultado de la suma es:", resultado)

if(op == "-"):
    resultado = num1 - num2
    print("El resultado de la resta es:", resultado)

if(op== "*"):
    resultado = num1 * num2
    print("El resultado de la multiplicación es:", resultado)

if op == "/":
    resultado = num1 / num2
    print("El resultado de la multiplicación es:", resultado)