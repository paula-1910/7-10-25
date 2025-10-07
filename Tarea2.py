import random
import timeit

# Contar hasta 10
def contar_hasta_10():
    for i in range(1, 11):
        print(i)

# Sumar una lista de 100 elementos que solo contiene números enteros
def sumar_enteros():
    lista_enteros = [random.randint(1, 100) for _ in range(100)]
    suma = sum(lista_enteros)
    print("Lista de enteros:", lista_enteros)
    print("Suma total (enteros):", suma)

# Sumar una lista de 100 elementos que contiene enteros o floats
def sumar_mixta():
    lista_mixta = [random.choice([random.randint(1, 100), random.uniform(1, 100)]) for _ in range(100)]
    suma = sum(lista_mixta)
    print("Lista mixta:", lista_mixta)
    print("Suma total (mixta):", suma)

if __name__ == "__main__":
    print("Contando hasta 10:")
    tiempo_contar = timeit.timeit(contar_hasta_10, number=1)
    print(f"Tiempo total (contar_hasta_10): {tiempo_contar:.6f} segundos\n")

    print("Sumando lista de enteros:")
    tiempo_enteros = timeit.timeit(sumar_enteros, number=1)
    print(f"Tiempo total (sumar_enteros): {tiempo_enteros:.6f} segundos\n")

    print("Sumando lista mixta (enteros y floats):")
    tiempo_mixta = timeit.timeit(sumar_mixta, number=1)
    print(f"Tiempo total (sumar_mixta): {tiempo_mixta:.6f} segundos\n")
