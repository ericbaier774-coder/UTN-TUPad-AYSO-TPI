# SecurityTools – UTN TUPaD

Trabajo Práctico Integrador de **Arquitectura y Sistemas Operativos**  
Tecnicatura Universitaria en Programación a Distancia – UTN  

---

## Descripción

Aplicación modular en Python que implementa herramientas básicas de seguridad informática. Cada módulo demuestra un concepto distinto de la **Triada CIA** (Confidencialidad, Integridad, Autenticación).

---

## Módulos

| # | Archivo | Concepto demostrado |
|---|---------|-------------------|
| 1 | `verificacion_contrasena.py` | Autenticación – fortaleza de contraseñas |
| 2 | `hash_archivos.py` | Integridad – hashes MD5 y SHA-256 |
| 3 | `cifrado_fernet.py` | Confidencialidad – cifrado simétrico AES |

---

## Requisitos

- Python 3.x
- Librería `cryptography`

```bash
python -m pip install cryptography
```

---

## Uso

```bash
python main.py
```

Se abre un menú interactivo con las opciones numeradas. Elegís el módulo y seguís las instrucciones en pantalla.

---

## Estructura

```
security_tools/
    main.py
    verificacion_contrasena.py
    hash_archivos.py
    cifrado_fernet.py
    README.md
```

---

## Autor

Eric Baier – UTN TUPaD  
Materia: Arquitectura y Sistemas Operativos  
Año: 2026