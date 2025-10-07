import tracemalloc
import time
import matplotlib.pyplot as plt

# ==============================
# Función con lista
# ==============================
def crear_lista(n):
    lista = [i for i in range(n)]
    return lista


# ==============================
# Función con generador
# ==============================
def crear_generador(n):
    def generador():
        for i in range(n):
            yield i
    return generador()


# ==============================
# Función para medir memoria y tiempo
# ==============================
def medir_memoria_y_tiempo(func, n):
    tracemalloc.start()
    inicio = time.time()

    resultado = func(n)

    # Si es generador, consumirlo para medir uso real
    if hasattr(resultado, "__iter__") and not isinstance(resultado, list):
        _ = sum(resultado)

    fin = time.time()
    memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return (memoria_pico / (1024 * 1024)), (fin - inicio)  # MB, segundos


# ==============================
# Programa principal
# ==============================
if __name__ == "__main__":
    tamaños = [10**4, 10**5, 10**6]  # Puedes probar con 10**7 si tienes suficiente RAM
    mem_lista, mem_gen = [], []
    tiempo_lista, tiempo_gen = [], []

    print("\n========== COMPARACIÓN LISTA vs GENERADOR ==========\n")
    for n in tamaños:
        print(f"--- Tamaño n = {n} ---")

        memL, tL = medir_memoria_y_tiempo(crear_lista, n)
        memG, tG = medir_memoria_y_tiempo(crear_generador, n)

        mem_lista.append(memL)
        mem_gen.append(memG)
        tiempo_lista.append(tL)
        tiempo_gen.append(tG)

        print(f"Memoria lista: {memL:.2f} MB | Tiempo: {tL:.4f} s")
        print(f"Memoria generador: {memG:.2f} MB | Tiempo: {tG:.4f} s\n")

    # ==============================
    # Gráfica comparativa
    # ==============================
    plt.figure(figsize=(10, 5))

    # Gráfico de memoria
    plt.subplot(1, 2, 1)
    plt.plot(tamaños, mem_lista, marker='o', label='Lista')
    plt.plot(tamaños, mem_gen, marker='o', label='Generador')
    plt.xlabel("Tamaño de entrada (n)")
    plt.ylabel("Memoria pico (MB)")
    plt.title("Uso de memoria: Lista vs Generador")
    plt.leg
