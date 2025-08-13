nombre = "python"
print("hola mundo desde", nombre)

# Variables numericas
edad = 25 #int
altura = 1.75 #float

# Variables String
nombre = "Bruno Diaz"

# Variables boolean
bandera = True 

#Primera forma
print("\nPrint tradicional")
print("_________")
print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Estoy vivo:", bandera)

# Segunda forma de imprimir "Concatenacion"
print("\nPrint moderno")
print("_________")
print(F"Mi nombre es: {nombre}")
print(F"Mi edad es: {edad}")
print(F"Mi altura es: {altura}")
print(F"Estoy vivo: {bandera}")
print(F"Mi nombre es: {nombre} mi edad es: {edad} mi altura es {altura} estoy vivo: {bandera}")

# Entrada de datos
print("\nEntrada de datos")
print("_________")
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
altura = float(input("Ingresa tu altura: "))
bandera = input("Estas vivo? (True/False): ")


print("\nPrint moderno")
print("_________")
print(F"Mi nombre es: {nombre}")
print(F"Mi edad es: {edad}")
print(F"Mi altura es: {altura}")
print(F"Estoy vivo: {bandera}")