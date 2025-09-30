# Calculadora interactiva - Variables y operadores básicos

print("=== CALCULADORA INTERACTIVA ===")

# Pedir números al usuario
num1 = input("Ingresa el primer número: ")
num2 = input("Ingresa el segundo número: ")

# Mostrar menú de operaciones
print("\nOperaciones disponibles:")
print("1. Suma (+)")
print("2. Resta (-)")
print("3. Multiplicación (*)")
print("4. División (/)")
print("5. Módulo (%)")
print("6. Potencia (**)")

# Pedir la operación
opcion = input("\nElige una operación (1-6): ")

# Realizar la operación seleccionada
if opcion == "1":
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")
elif opcion == "2":
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")
elif opcion == "3":
    resultado = num1 * num2
    print(f"Resultado: {num1} * {num2} = {resultado}")
elif opcion == "4":
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
    else:
        print("Error: No se puede dividir entre cero")
elif opcion == "5":
    if num2 != 0:
        resultado = num1 % num2
        print(f"Resultado: {num1} % {num2} = {resultado}")
    else:
        print("Error: No se puede calcular módulo con cero")
elif opcion == "6":
    resultado = num1 ** num2
    print(f"Resultado: {num1} ** {num2} = {resultado}")
else:
    print("Opción no válida. Por favor elige del 1 al 6.")