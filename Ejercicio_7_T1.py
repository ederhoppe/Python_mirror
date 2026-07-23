"""7. Escribe un programa que te permita ingresar una cadena de texto y 
el resultado sea esa misma cadena pero en orden totalmente invertido"""

print('Bienvenido al espejo de frases')
frase = str(input('¿Cual es la frase: '))
espejo = frase[::-1]
print(f'La version espejo es: {espejo}')