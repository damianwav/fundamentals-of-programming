# Precio de entrda para vistantes del Museo

print("==== Bienvenido al Museo de Antropología y Historia ===")

# Dar a conocer el número de visitantes

num_visitantes = int(input("Ingrese el número de visitantes: "))
total = 0

for visitante in range(num_visitantes):
  print ("---Nuevo visitante---")
  # Preguntar edad de la(s) personas
  edad = int(input("¿Qué edad tiene la persona?: "))
  print("\nLa persona está en:")
  #Para menores de 3

  if edad>=0 and edad<3:
    print("Entrada gratis")
    precio = 0 # Assign a price for free entry
  # Para menores de 18
  elif edad < 18:
     precio= 30
     print("Precio base: 30 (menor de edad)")

  #Precio para mayores de 18
  else:
    precio= 45
    print("Precio base: 45 (mayor de edad)")

  # Tabla de descuentos
  print("\n   Tabla de descuentos:")

  print("   Tipo de visitante \t Descuentos")
  print("===================================")
  print("   1.Adulto mayor            12%")
  print("   2.Profesor                10%")
  print("   3.Estudiante              10%")
  print("   4.Ninguno                 0%") # Changed to 0% as per the calculation below
  # Asignar Tipo de visitante
  print("Seleccione el tipo de visitante")
  opcion = int(input("Ingrese una opcion (1-4): "))

  if opcion == 1:
     precio = precio * 0.88
  elif opcion == 2:
     precio = precio * 0.9
  elif opcion == 3:
     precio = precio * 0.9
  elif opcion == 4:
       precio = precio
  else:
      print("Opción no válida, se cobra precio normal.")

  print("Precio final del boleto:", precio)
  total = total + precio

  #Break
  if total > 1000:
     print ("El monto supera 1000, se detiene la venta.")
     break

print("=== Total a pagar ===")
print("Total:", total)
