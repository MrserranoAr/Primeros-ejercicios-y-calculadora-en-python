print("Bienvenido a tu calculadora")

seguir = "si"

while seguir == "si":
    numero1 = int(input("Escribe el primer numero: "))
    numero2 = int(input("Escribe el segundo numero: "))

    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("Resultado:", numero1 + numero2)
    elif opcion == "2":
        print("Resultado:", numero1 - numero2)
    elif opcion == "3":
        print("Resultado:", numero1 * numero2)
    elif opcion == "4":
        if numero2 == 0:
            print("No se puede dividir entre cero")
        else:
            print("Resultado:", round(numero1 / numero2, 2))
    elif opcion == "5":
        print("Saliendo de la calculadora...")
        seguir = "no"
    else:
        print("Opcion no valida")

    if seguir == "si":
        seguir = input("Quieres hacer otra operacion? (si/no): ")

print("Gracias por usar la calculadora")