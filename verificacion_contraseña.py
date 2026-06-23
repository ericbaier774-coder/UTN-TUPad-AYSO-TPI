import re

def verificar_contrasena(contrasena):
    puntos = 0
    if len(contrasena) >= 8:
        puntos += 1
    if re.search(r'[A-Z]', contrasena):
        puntos += 1
    if re.search(r'[a-z]', contrasena):
        puntos += 1
    if re.search(r'[0-9]', contrasena):
        puntos += 1
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', contrasena):
        puntos += 1

    if puntos <= 2:
        return "Débil"
    elif puntos <= 3:
        return "Media"
    else:
        return "Fuerte"

def ejecutar():
    contrasena = input("  Ingresá una contraseña: ")
    resultado = verificar_contrasena(contrasena)
    print(f"\n  Fortaleza: {resultado}\n")