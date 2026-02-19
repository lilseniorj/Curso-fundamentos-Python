# Comillas dentro de comillas
print("Hola 'mundo'")
print('Hola "mundo"')

# Múltiples líneas con comillas triples
multiples = """Hola
Mundo"""
print(multiples)

palabra = "Python"
print(len(palabra)) #output: 6

texto = "Hola Mundo, desde el curso de Python"
estaIncluida = "Python" in texto
print(estaIncluida) #output: True la palabra "Python" está incluida en el texto y no puede estar en Miniscula
noIncluida = "Java" not in texto

print(noIncluida) #output: True la palabra "Java" no está incluida en el texto y no puede estar en Miniscula


mayuscula = texto.upper()
minuscula = texto.lower()
print(mayuscula) #output: HOLA MUNDO, DESDE EL CURSO
print(minuscula) #output: hola mundo, desde el curso de python


espacios = "   Hola Mundo   "
sinEspacios = espacios.strip()
print(sinEspacios) #output: Hola Mundo