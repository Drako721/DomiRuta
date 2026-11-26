from estructuras.lista_enlazada import ListaEnlazada

lista = ListaEnlazada()

print("Eliminar de lista vacía:", lista.eliminar(10))

lista.insertar_inicio(10)
lista.insertar_final(30)
lista.insertar_en(1, 20)

print("Lista:", lista)
print("Buscar 20:", lista.buscar(20))
print("Buscar 50:", lista.buscar(50))
print("Obtener posición 2:", lista.obtener(2))
print("Cantidad:", len(lista))

lista.eliminar(20)
print("Lista después de eliminar:", lista)

try:
    lista.obtener(10)
except IndexError:
    print("Posición inválida detectada")