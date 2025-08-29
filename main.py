from sumar import sumar
from resta import restar
from multiplicacion import multiplicar
from dividir import dividir
from suma_avanzada import suma_avanzada

def menu():
    while True:
        print("\n=== Calculadora ===")
        print("1. Sumar dos números")
        print("2. Restar dos números")
        print("3. Multiplicar dos números")
        print("4. Dividir dos números")
        print("5. Suma avanzada (N números)")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            a, b = float(input("Número 1: ")), float(input("Número 2: "))
            print("Resultado:", sumar(a, b))

        elif opcion == "2":
            a, b = float(input("Número 1: ")), float(input("Número 2: "))
            print("Resultado:", restar(a, b))

        elif opcion == "3":
            a, b = float(input("Número 1: ")), float(input("Número 2: "))
            print("Resultado:", multiplicar(a, b))

        elif opcion == "4":
            a, b = float(input("Número 1: ")), float(input("Número 2: "))
            print("Resultado:", dividir(a, b))

        elif opcion == "5":
            nums = input("Escribe números separados por espacio: ")
            lista = [float(x) for x in nums.split()]
            print("Resultado:", suma_avanzada(*lista))

        elif opcion == "6":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida")

if __name__ == "__main__":
    menu()
