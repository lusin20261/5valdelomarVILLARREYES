a = 0
while (a < 10):   
    print(a)
    a = a+1
a = input ("Ingresa la contraseña: ")
if(a == "12345") :
    print ("Bienvenidosxd")
elif (a == "1234"):
     print ("Incorrecto,falta el ultimo numero")
else:
    print ("contraseña correcta") 

print ("========================")
print (" MI CALCULADORA ")
print ("========================")

while True:
    print("")
    print("Que tipo de operacion deseas hacer?")
    print("1.Suma")
    print("2.resta")
    print("3.multiplicar")
    print("4.dividir")
    print("5.potencia")
    print("6.radicacion")
    print("7.salir")
    print("--------------------------------------------------")

    Opcion = input ("elije una operacion")

    if  Opcion == "1":
        num1 = input("Ingresa el primer numero:")
        num1 = input("num1")
        num2 = input("Ingresa el segundo numero:")
        num2 = input("el resultado de la suma es:")