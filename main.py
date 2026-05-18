aldo = 1000.0
while True:
    print("Bienvenido a su cajero automático ")
    print("Menú del Cajero")
    print("1. Consultar saldo actual ")
    print("2. Depositar dinero ")
    print("3. Retirar dinero")
    print("4. Salir del programa")
    opcion = input("Elija una opción del 1 al 4: ")
    if opcion == "1":
        print("MC/Consultar saldo actual")
        print(f"Tu saldo es: ${saldo:.2f}")
        while True:
            salida_vuelta = input("¿Desea regresar al Menú del Cajero? (si/no): ")
            if salida_vuelta == "si":
                break
            elif salida_vuelta == "no":
                print("Has salido del programa")
            else:
                print("Escribe si o no: ")
    elif opcion == "2":
                    while True:
                        print("MC/Depositar dinero")
                        deposito = float(input("¿Cuanto desea depositar?: "))
                        if deposito <= 0:
                            print ("El deposito debe de ser mayor a 0")
                        elif deposito >= 0:
                            saldo+=deposito
                            print(f"Deposito completado, ahora tienes ${saldo:.2f}")
                        else:
                            print("Error, digite la cantidad correcta")
                        
                        salida_vuelta = input("¿Desea regresar al Menú del Cajero? (si/no): ")
                        if salida_vuelta == "si":
                                break
                        elif salida_vuelta == "no":
                                print("Has salido del programa")

                        else:
                                print("Escribe si o no: ")
    elif opcion == "3":
          while True:
            print("MC/Retirar dinero")
            retiro = float(input("¿Cuanto desea retirar?: "))
            if retiro <= 0:
                print ("El retiro debe de ser mayor a 0")
            else:
                saldo-=retiro
                print(f"retiro completado, ahora tienes ${saldo:.2f}")
                salida_vuelta = input("¿Desea regresar al Menú del Cajero? (si/no): ")
                if salida_vuelta == "si":
                        break
                elif salida_vuelta == "no":
                        print("Has salido del programa")