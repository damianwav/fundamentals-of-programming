print("----------------USO DE TUPLAS----------------")
# 1. Crea una tupla llamada "numeros" que contenga, al menos, cinco números. 
numeros = (1, 2, 3, 4, 5)

# 2. Accede al tercer elemento de la tupla e imprímelo en pantalla. 
print("el 3er elemento es:", numeros[2])

# 3. Por medio de una captura, agrega dos números adicionales a la tupla (emplea input). 
try:
    n1 = int(input("dame un numero: "))
    n2 = int(input("dame otro numero: "))
    
    lista = list(numeros)
    lista.append(n1)
    lista.append(n2)
    
    numeros = tuple(lista)
    print("La nueva tupla es:", numeros)
except ValueError:
    print("eso no es un numero entero, intentalo de nuevo")

# 4. Convierte la tupla en una lista y, después, ordena los elementos. 
lista = list(numeros)
lista.sort()
print("mi lista ordenada:", lista)

# 5. Crea una función que reciba la tupla de números como parámetro y retorne la suma de todos los elementos.
def suma(t):
    total = 0
    for i in t:
        total += i
    return total

# 6. Aplica la función creada en el paso anterior a la tupla y, luego, muestra el resultado. 
total = suma(numeros)
print("la suma de los elementos es:", total)



print("----------------USO DE DICCIONARIOS----------------")
# 1. Crea un diccionario llamado "contactos" con, al menos, tres entradas, donde las claves sean los nombres de las personas y los valores correspondan a sus números de teléfono.
contactos = {
    "Ana": "55-1234-5678",
    "Luis": "55-8765-4321",
    "Sofia": "55-1122-3344"
}
print("mis contactos:", contactos)

# 2. Por medio de una captura, agrega un nuevo contacto al diccionario.
nuevo_nombre = input("nombre del nuevo contacto: ")
nuevo_tel = input(f"telefono de {nuevo_nombre}: ")
contactos[nuevo_nombre] = nuevo_tel
print("contactos actualizados:", contactos)

# 3. Itera sobre las claves del diccionario e imprime en pantalla los nombres de los contactos.
print("aqui estan los nombres:")
for n in contactos:
    print(n)

# 4. Crea una función que reciba el diccionario de contactos y un nombre como parámetro para que, posteriormente, retorne el número de teléfono correspondiente al contacto ingresado.
def buscar_tel(d, n):
    return d.get(n, "no existe")

# 5. Aplica la función creada en el paso anterior para buscar el número de teléfono de uno de los contactos y muestra el resultado.
busqueda = "Luis"
tel = buscar_tel(contactos, busqueda)
print(f"el telefono de {busqueda} es: {tel}")



print("----------------USO DE EXCEPCIONES----------------")
# 1. Crea un programa que solicite al usuario que ingrese dos números enteros.
# 2. Utiliza un bloque try-except para manejar la excepción que ocurrirá si el usuario ingresa un valor no numérico.
try:
    n1 = input("dame el primer numero: ")
    n2 = input("dame el segundo numero: ")
    
    num1 = int(n1)
    num2 = int(n2)
    
    if num2 == 0:
        raise ValueError("error: no se puede dividir entre cero")
    else:
        print("la suma es:", num1 + num2)
        print("la division es:", num1 / num2)
        
except ValueError:
    print("error: solo acepta numeros, no letras")
except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
        
# No supe como hacer lo de ZeroDivisionError



print("----------------USO DE STRINGS----------------")
# mi variable de texto
mensaje = "Hola profe."

# para ver cuantos caracteres tiene
print("la longitud del mensaje es:", len(mensaje))

# lo convierto a mayusculas
mensaje_upper = mensaje.upper()
print("en mayusculas:", mensaje_upper)

# reemplazo una palabra
mensaje_nuevo = mensaje.replace("Hola", "Hello")
print("con la palabra cambiada:", mensaje_nuevo)

# funcion para contar palabras
def contar_las_palabras(texto):
    palabras_lista = texto.split()
    contador = 0
    for p in palabras_lista:
        contador += 1
    return contador

# la aplico
cuantas_hay = contar_las_palabras(mensaje)
print("hay", cuantas_hay, "palabras en el mensaje.")


print("----------------MENÚ PRINCIPAL----------------")
# mi menu
while True:
    print("\nQue quieres hacer?")
    print("1. probar tuplas")
    print("2. probar diccionarios")
    print("3. probar excepciones")
    print("4. probar strings")
    print("5. salir")
    
    opcion = input("elige una opcion: ")
    
    if opcion == "1":
        print("seccion de tuplas...")
    elif opcion == "2":
        print("seccion de diccionarios...")
    elif opcion == "3":
        print("seccion de excepciones...")
    elif opcion == "4":
        print("seccion de strings...")
    elif opcion == "5":
        print("adiós!")
        break
    else:
        print("esa opcion no existe, elije de 1 a 5")
