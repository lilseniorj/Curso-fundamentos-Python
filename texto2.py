# ind 01234

texto = "Este es un texto"

print(texto[0:16]) # E

cursor = "Este es un cursor de JavaScript, JavaScript"
print(cursor.replace("JavaScript", "Python")) # Este es un cursor de Python

textoDividido = texto.split(" ")
print(textoDividido) # ['Este', 'es', 'un', 'texto']


"Normalización"

text2 = "   Este es un texto con espacios al inicio y al final  y MAYUSCULAS  "
print("mayusculas".lower() in text2.lower()) # mayusculas