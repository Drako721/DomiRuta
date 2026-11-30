
# Análisis técnico - DomiRuta Manizales

## Fase 1: Listas enlazadas y recursión

### Implementación de la lista enlazada

Se implementó una lista enlazada simple mediante nodos,
donde cada nodo almacena un dato y una referencia al
siguiente nodo.

Esta estructura permite almacenar el historial de pedidos
de cada cliente de manera dinámica, sin utilizar las
colecciones propias de Python.

### Implementación de la recursión

Se desarrollaron cuatro funciones recursivas:

- sumar_valores: calcula el valor total de los pedidos.
- contar_urgentes: cuenta los pedidos urgentes.
- buscar_recursivo: busca un elemento en la lista.
- invertir_lista: invierte físicamente la lista enlazada.

Cada función contiene un caso base que permite finalizar
la recursión y un caso recursivo que permite continuar
procesando los nodos.

### Límite de recursión en Python

Python establece un límite de profundidad de recursión,
que normalmente es de aproximadamente 1000 llamadas.

Este límite puede consultarse mediante la función
sys.getrecursionlimit() del módulo sys.

Cuando una función supera este límite, Python genera
una excepción llamada RecursionError.

En DomiRuta, esta limitación puede afectar las funciones
recursivas cuando un historial contiene una cantidad
muy grande de pedidos.

Para sistemas de mayor tamaño podrían utilizarse
soluciones iterativas. Sin embargo, en este proyecto
se utiliza la recursión para comprender y aplicar
los conceptos estudiados durante el curso.

### Conclusión de la fase 1

La implementación de nodos, listas enlazadas y funciones
recursivas permitió establecer las bases del sistema
DomiRuta, facilitando el almacenamiento de clientes
y pedidos, así como el procesamiento de sus historiales.
