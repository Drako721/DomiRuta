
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

## Fase 2: Pilas, colas y tablas hash

### Implementacion de la pila 
se desarrollo una pila mediante nodos siguiendo el principio de LIFO donde el ultimo elemento ingresado es el primero en salir

### Implementacion de la cola simple 
se implemento una cola mediante nodos siguiendo el principio de FIFO, donde el primero en entrar es el primero en salir. Esta estructura sirve como base para poder ordenar los pedidos

### Implementacion de la cola de prioridad 
para desarrollar la cola de prioridad se utilizaron dos colas simples: una para los pedidos urgentes y otra para los pedidos normales.Esto permite que los pedidos urgentes, conservando el orden de llegada entre los pedidos que pertenecen a una misma prioridad, facilita que se administren los pedidos sin realizar ordenamientos adicionales.

### Clase operacion 
se implemento la clase operacion para almacenar el tipo de accion realizada, el pedido afectado y su estado anterior. Almacena una pila, permitiendo recuperar la información necesaria para deshacer los cambios realizados.

### Implementacion de tabla hash
Se desarrollo una tabla hash para optimizar el registro y la busqueda de clientes mediante su codigo.Cuenta con una capacidad de 11 posiciones y utiliza la siguiente funcion hash : Posicion = codigo % capacidad. Cuando el factor de carga supera 0,75 la tabla aumenta su capacidad al siguiente numero primero a partir del doble de la capacidad anterior y redistribuye los elementos almacenados.Permitiendo una distribucion adecauda de los clientes y favorece la busqueda.

### Gestor de pedidos
Se encarga de intergrar las estructuras desarrolladas durante las primeras durante las primeras dos fases del proyectos. Utiliza lista enlazadas para almacenar los pedidos, una cola de prioridad para administrar los pedidos pendientes, una pila para registrar las operaciones y una tabla hash para consultar los clientes.

### Integracion con el menu principal 
se actualizo el menu principal para incorporar las nuevas funcionalidades del sistema, conservando las operaciones desarrolladas durante la primera fase.
La busqueda de clientes mediante la lista enlaza fue sustituida por la busqueda mediante la tabla hash, mientras que la administracion de los pedidos paso a realizarse mediante el gestor de pedidos.

### Pruebas realizadas
Se realizaron pruebas para comprobar el funcionamiento de las estructuras y su integración con el sistema.Entre las principales pruebas se encuentran:
Inserción y eliminación de elementos en la pila.
Funcionamiento FIFO de la cola simple.
Atención prioritaria de pedidos urgentes.
Resolución de colisiones en la tabla hash.
Redimensionamiento de la tabla hash.
Creación, asignación, cancelación y entrega de pedidos.
Restauración de estados mediante la opción deshacer.

### Experimento de rendimiento 
Se generaron 10.000 clientes con códigos aleatorios y se almacenaron en ambas estructuras. Posteriormente, se realizaron 1.000 búsquedas utilizando los mismos códigos.
Para medir los tiempos de ejecución se utilizó la función time.perf_counter() de Python.

### Resultados del experimento

| Característica | Lista enlazada | Tabla hash |
| Clientes registrados | 10000 | 10000 |
| Búsquedas realizadas | 1000 | 1000 |
| Clientes encontrados | 1000 | 1000 |
| Tiempo en segundos | 0.331867 | 0.00110430 |
| Complejidad promedio | O(n) | O(1) |
| Complejidad en el peor caso | O(n) | O(n) |

### Analisis de resultados
En la ejecución realizada, la tabla hash presentó un tiempo de búsqueda aproximadamente 300,52 veces menor que el de la lista enlazada, lo que representa una reducción del tiempo de ejecución del 99,67 %.

Esta diferencia se debe a que la lista enlazada necesita recorrer secuencialmente sus nodos, mientras que la tabla hash calcula directamente la posición donde debe buscar el cliente.

Los resultados justifican la utilización de la tabla hash para consultar clientes dentro del sistema DomiRuta

### Conclusion de la fase 2 
Durante esta fase se logró mejorar el funcionamiento del sistema mediante la implementación e integración de pilas, colas, colas de prioridad y tablas hash.

Cada estructura cumple una función específica dentro del proyecto. La pila permite deshacer operaciones, las colas administran los pedidos según su llegada y prioridad, y la tabla hash optimiza la búsqueda de clientes.

La integración de estas estructuras permitió construir un sistema de gestión de pedidos más organizado, eficiente y funcional, estableciendo las bases necesarias para continuar con la tercera fase del proyecto.

## Fase 3: Árboles binarios de búsqueda

### Implementación del BST

Se desarrolló un árbol binario de búsqueda mediante nodos que contienen un dato y dos referencias, correspondientes al hijo izquierdo y al hijo derecho.

Se implementaron los métodos de inserción, búsqueda, eliminación, mínimo, máximo, altura, conteo de nodos y conteo de hojas.

Para la eliminación se consideraron los tres casos posibles: nodos sin hijos, nodos con un hijo y nodos con dos hijos.

### Recorridos

Se implementaron los recorridos inorden, preorden y postorden mediante recursividad. Para el recorrido por niveles se reutilizó la cola simple desarrollada durante la segunda fase.

### Directorio de clientes

Se desarrolló la clase DirectorioClientes para almacenar los clientes en el árbol binario de búsqueda, utilizando su código como criterio de comparación.

Para permitir estas comparaciones se implementaron los métodos especiales `__lt__` y `__eq__` en la clase Cliente.

### Reportes

El reporte ordenado utiliza el recorrido inorden para presentar los clientes de menor a mayor código.

El reporte por rango utiliza la poda de ramas para evitar recorrer aquellos subárboles que no pueden contener clientes dentro del intervalo solicitado.

### Decisiones de diseño

Se mantiene la tabla hash para realizar búsquedas individuales de clientes, mientras que el árbol binario permite generar reportes ordenados y por rango.

Esta combinación permite aprovechar las ventajas de ambas estructuras sin duplicar los objetos que representan a los clientes.

### Conclusión de la fase 3

El árbol binario de búsqueda complementa las estructuras desarrolladas durante las fases anteriores y permite incorporar funcionalidades de organización y generación de reportes al sistema DomiRuta.