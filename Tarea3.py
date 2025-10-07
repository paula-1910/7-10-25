from memory_profiler import profile
import matplotlib.pyplot as plt
import time

# ==============================
# Función con lista
# ==============================
@profile
def crear_lista(n):
    lista = [i for i in range(n)]
    return lista


# ==============================
# Función con generador
# ==============================
@profile
def crear_generador(n):
    def generador():
        for i in range(n):
            yield i
    return generador()


# ==============================
# Ejecución y medición
# ==============================
def medir_memoria_y_tiempo(func, n):
    """Ejecuta una función y mide su tiempo de ejecución."""
    inicio = time.time()
    resultado = func(n)
    if hasattr(resultado, "__iter__") and not isinstance(resultado, list):
        # Consumir el generador
        _ = sum(resultado)
    fin = time.time()
    return fin - inicio


# ==============================
# Programa principal
# ==============================
if __name__ == "__main__":
    tamaños = [10**4, 10**5, 10**6]  # Puedes aumentar a 10**7 si tu RAM lo permite
    tiempos_lista = []
    tiempos_generador = []

    print("\n========== COMPARACIÓN LISTA vs GENERADOR ==========\n")
    for n in tamaños:
        print(f"\n--- Tamaño n = {n} ---")

        t_lista = medir_memoria_y_tiempo(crear_lista, n)
        t_generador = medir_memoria_y_tiempo(crear_generador, n)

        tiempos_lista.append(t_lista)
        tiempos_generador.append(t_generador)

        print(f"Tiempo lista: {t_lista:.4f} s")
        print(f"Tiempo generador: {t_generador:.4f} s")

    # ==============================
    # Gráfica comparativa
    # ==============================
    plt.figure(figsize=(8, 5))
    plt.plot(tamaños, tiempos_lista, marker='o', label='Lista')
    plt.plot(tamaños, tiempos_generador, marker='o', label='Generador')
    plt.xlabel("Tamaño de entrada (n)")
    plt.ylabel("Tiempo de ejecución (segundos)")
    plt.title("Comparación de rendimiento: Lista vs Generador")
    plt.legend()
    plt.grid(True)
    plt.show()

    print("\n Ejecución completa. Para ver el uso de memoria:")
    print("   python -m memory_profiler comparacion_memoria.py")
