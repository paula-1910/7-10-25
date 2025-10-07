import time
import random

# Contar hasta 10 con un sleep de 1 segundo entre cada número
def contar_hasta_10():
    for i in range(1, 11):
        print(i)
        time.sleep(1)  # Espera 1 segundo entre cada número

# Sumar una lista de 100 elementos que solo contiene números enteros
def sumar_enteros():
    lista_enteros = [random.randint(1, 100) for _ in range(1000)]
    suma = sum(lista_enteros)
    print("Lista de enteros:", lista_enteros)
    print("Suma total (enteros):", suma)

# Sumar una lista de 100 elementos que contiene enteros o floats
def sumar_mixta():
    lista_mixta = [random.choice([random.randint(1, 100), random.uniform(1, 100)]) for _ in range(1000)]
    suma = sum(lista_mixta)
    print("Lista mixta:", lista_mixta)
    print("Suma total (mixta):", suma)

# Ejecución de las funciones
if __name__ == "__main__":
    print("Contando hasta 10:")
    contar_hasta_10()

    print("\nSumando lista de enteros:")
    sumar_enteros()

    print("\nSumando lista mixta (enteros y floats):")
    sumar_mixta()
