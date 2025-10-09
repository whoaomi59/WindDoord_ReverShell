import base64

# codificar archivo (lectura en binario)
with open("./servidor_intefaz/Shell.py", "rb") as f:
    data = f.read()

b64 = base64.b64encode(data)  # bytes en base64

# guardar resultado en un archivo de texto
with open("archivo_ejemplo.py.b64", "wb") as out:
    out.write(b64)
