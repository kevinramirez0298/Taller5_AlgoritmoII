import random
import time

cantidades = [100,500,1000,2000,5000]

def prueba_unidimensional1(cantidad):
    datos=[random.uniform(0,5)]
    inicio = time.perf_counter()
    suma = 0
    mayor = datos[0]
    for valor in datos:
        suma += valor
        if valor > mayor:
            mayor = valor
    fin = time.perf_counter()
    return fin - inicio
def prueba_bidimensional(filas, columnas):
    matriz = [
        [random.uniform(0, 5) for _ in range(columnas)]
        for _ in range(filas)
    ]
    inicio = time.perf_counter()
    suma = 0
    mayor = matriz[0][0]
    for fila in matriz:
        for valor in fila:
            suma += valor
            if valor > mayor:
                mayor = valor
    fin = time.perf_counter()
    return fin - inicio
print("Cantidad\tTiempo Uni\tTiempo Bi (5 col)\tTiempo Bi (20 col)")
print("-"*70)

for n in cantidades:
    tiempo_uni = prueba_unidimensional1(n)
    tiempo_bi_5 = prueba_bidimensional(n, 5)
    tiempo_bi_20 = prueba_bidimensional(n, 20)
    
    print(f"{n}\t\t{tiempo_uni:.8f}\t{tiempo_bi_5:.8f}\t\t{tiempo_bi_20:.8f}")
