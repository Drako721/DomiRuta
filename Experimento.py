import random 
import time 

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente

def buscar_en_lista(clientes: ListaEnlazada[Cliente], codigo:int) -> Cliente | None:
    """Buscamos un cliente en la lista enlazada."""

    actual = clientes._cabeza
    while actual is not None:
       if actual._dato.codigo == codigo :
           return actual._dato

       actual = actual._siguiente

    return None

def ejecutar_experimento() -> None:
    """Comparamos el rendimiento de las estructuras."""

    random.seed(42)
    cantidad_clientes = 10000
    cantidad_busquedas = 1000

    lista_clientes = ListaEnlazada[Cliente]()
    tabla_clientes = TablaHash[Cliente]()
    consultas = ListaEnlazada[int]()

    print ("Generando clientes ...")

    for i in range(cantidad_clientes):
        codigo = random.randint(1,1000000)

        while tabla_clientes.buscar(codigo) is not None:
            codigo = random.randint(1,1000000)

        cliente = Cliente (codigo,f"Cliente{i + 1}","3101234567","centro")
        lista_clientes.insertar_final(cliente)
        tabla_clientes.insertar(codigo,cliente)

    print ("Clientes generados: ",len(lista_clientes))

    print ("Generando codigos de busqueda ...")

    for i in range(cantidad_busquedas):
        posicion = random.randint(0, cantidad_clientes - 1)

        cliente = lista_clientes.obtener(posicion)
        consultas.insertar_final(cliente.codigo)

    encontrados_lista = 0
    inicio_lista = time.perf_counter()
    actual = consultas._cabeza

    while actual is not None:
        cliente = buscar_en_lista(lista_clientes, actual._dato)
        if cliente is not None:
            encontrados_lista += 1
        actual = actual._siguiente

    fin_lista= time.perf_counter()
    tiempo_lista = fin_lista - inicio_lista

    encontrados_hash = 0
    inicio_hash= time.perf_counter()
    actual = consultas._cabeza

    while actual is not None:
        cliente = tabla_clientes.buscar(actual._dato)
        if cliente is not None :
            encontrados_hash += 1
        actual = actual._siguiente

    fin_hash = time.perf_counter()
    tiempo_hash = fin_hash - inicio_hash

    assert encontrados_lista == cantidad_busquedas
    assert encontrados_hash == cantidad_busquedas

    print ("\n ====== RESULTADOS =======")

    print("Cantidad de clientes: ", cantidad_clientes)
    print("Cantidad de busquedas: ", cantidad_busquedas)

    print("\nLista enlazada")
    print("Clientes encontrados: ", encontrados_lista)
    print(f"Tiempo: {tiempo_lista: 8f} segundos")

    print ("\nTabla hash: ")
    print ("Clientes encontrados: ", encontrados_hash)
    print(f"Tiempo: {tiempo_hash:.8f} segundos")

    if tiempo_hash > 0:

        diferencia = tiempo_lista/tiempo_hash

        print("\nComparaciones:")
        print(f"Relacion de tiempos: {diferencia :.2f} veces")

    if tiempo_hash < tiempo_lista:
        print("La tabla hash fue mas rapida.")

    elif tiempo_lista < tiempo_hash:
        print ("La lista enlazada fue mas rapida.")
    else:
        print("Ambas estructuras tuvieron el mismo tiempo.")

if __name__ == "__main__":
    ejecutar_experimento()