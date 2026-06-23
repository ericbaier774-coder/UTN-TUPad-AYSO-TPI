from cryptography.fernet import Fernet

def cifrar_mensaje(mensaje):
    clave = Fernet.generate_key()
    f = Fernet(clave)
    mensaje_bytes = mensaje.encode()
    cifrado = f.encrypt(mensaje_bytes)
    descifrado = f.decrypt(cifrado).decode()
    return clave, cifrado, descifrado

def ejecutar():
    mensaje = input("  Ingresá un mensaje: ")
    clave, cifrado, descifrado = cifrar_mensaje(mensaje)
    print(f"\n  Clave:      {clave.decode()}")
    print(f"  Cifrado:    {cifrado.decode()}")
    print(f"  Descifrado: {descifrado}\n")