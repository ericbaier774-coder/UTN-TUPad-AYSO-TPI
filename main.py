# main.py
import verificacion_contraseña as mod1
import hash_archivos as mod2
import cifrado_fernet as mod3

def mostrar_menu():
    print("\n" + "="*45)
    print("|" + " "*43 + "|")
    print("|     HERRAMIENTAS DE SEGURIDAD INFORMATICA  |")
    print("|" + " "*43 + "|")
    print("="*45)
    print("|  1. Verificador de contraseñas              |")
    print("|  2. Hash de archivos                        |")
    print("|  3. Cifrado de mensajes (Fernet)            |")
    print("|  0. Salir                                   |")
    print("="*45)

def main():
    while True:
        mostrar_menu()
        opcion = input("\n  Elegí una opción: ")

        if opcion == "1":
            print("\n" + "="*45)
            print("|       VERIFICADOR DE CONTRASEÑAS        |")
            print("="*45)
            mod1.ejecutar()

        elif opcion == "2":
            print("\n" + "="*45)
            print("|           HASH DE ARCHIVOS              |")
            print("="*45)
            mod2.ejecutar()

        elif opcion == "3":
            print("\n" + "="*45)
            print("|      CIFRADO DE MENSAJES - FERNET       |")
            print("="*45)
            mod3.ejecutar()

        elif opcion == "0":
            print("\n  Saliendo del programa. Hasta luego.\n")
            break

        else:
            print("\n  Opción inválida. Ingresá 1, 2, 3 o 0.")

main()