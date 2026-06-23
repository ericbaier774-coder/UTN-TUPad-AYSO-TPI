import hashlib

def calcular_hash(texto):
    md5 = hashlib.md5(texto.encode()).hexdigest()
    sha256 = hashlib.sha256(texto.encode()).hexdigest()
    return md5, sha256

def ejecutar():
    contenido_original = "Arquitectura y Sistemas 2025"
    contenido_modificado = "Arquitectura y Sistemas 2025 "

    print("  Archivo ORIGINAL:")
    print(f"  Contenido: '{contenido_original}'")
    md5, sha256 = calcular_hash(contenido_original)
    print(f"  MD5:    {md5}")
    print(f"  SHA256: {sha256}")

    print()

    print("  Archivo MODIFICADO (agregamos un espacio al final):")
    print(f"  Contenido: '{contenido_modificado}'")
    md5, sha256 = calcular_hash(contenido_modificado)
    print(f"  MD5:    {md5}")
    print(f"  SHA256: {sha256}\n")