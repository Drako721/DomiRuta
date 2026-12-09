# DomiRuta Manizales

Sistema de gestión de domicilios desarrollado en Python mediante estructuras de datos implementadas desde cero.

## Información académica

- Universidad de Caldas.
- Programa: Ingeniería en Informática.
- Asignatura: Estructuras de Datos Aplicadas.
- Docente: Julián David Buitrago Orozco.

## Integrantes

- Juan Jose Sepulveda Hurtado.
- Thomas Giraldo Duque.
- Harol Steven Arias.

## Requisitos

- Python 3.10 o superior.
- Versión utilizada durante el desarrollo: Python 3.13.
- Git para el control de versiones.
- No requiere instalar librerías externas.

## Descripción del proyecto

DomiRuta es un sistema de gestión de domicilios que permite registrar clientes, administrar pedidos, priorizar pedidos urgentes, deshacer operaciones y generar reportes de clientes.

El proyecto aplica los conceptos de programación orientada a objetos, recursividad y estructuras de datos estudiados durante el curso.

## Estructuras de datos implementadas

| Estructura | Aplicación en el sistema |
|---|---|
| Lista enlazada simple | Almacenamiento del historial de pedidos. |
| Pila | Registro de operaciones para deshacer acciones. |
| Cola simple | Administración de elementos mediante FIFO. |
| Cola de prioridad | Atención preferencial de pedidos urgentes. |
| Tabla hash | Búsqueda eficiente de clientes mediante su código. |
| Árbol BST | Reportes de clientes ordenados y por rango de códigos. |
| Recursividad | Cálculos sobre historiales y operaciones del árbol. |

## Ejecución del programa

Abrir una terminal desde la carpeta principal del proyecto y ejecutar:

```bash
python main.py
```

En Windows también se puede utilizar:

```powershell
py main.py
```

## Menú principal

| Opción | Funcionalidad |
|---|---|
| 1 | Registrar cliente. |
| 2 | Buscar cliente por código. |
| 3 | Crear pedido. |
| 4 | Consultar historial de pedidos. |
| 5 | Mostrar clientes ordenados por código. |
| 6 | Asignar siguiente pedido. |
| 7 | Cancelar pedido. |
| 8 | Ver cola de espera. |
| 9 | Deshacer última operación. |
| 10 | Entregar pedido. |
| 11 | Consultar clientes por rango de códigos. |
| 0 | Salir del sistema. |

## Ejecución de las pruebas

Para comprobar el funcionamiento de las estructuras de datos y los servicios, ejecutar:

```bash
python pruebas.py
```

## Experimento de rendimiento

Para ejecutar la comparación entre la lista enlazada y la tabla hash:

```bash
python Experimento.py
```

El experimento utiliza 10.000 clientes y realiza 1.000 búsquedas en ambas estructuras.

En la medición realizada por el grupo, la lista enlazada obtuvo un tiempo de 0.331867 segundos, mientras que la tabla hash obtuvo un tiempo de 0.00110430 segundos.

Los resultados y su interpretación se encuentran en `ANALISIS.md`.

## Organización del proyecto

- `estructuras/`: implementación de las estructuras de datos.
- `modelo/`: clases que representan clientes, pedidos y operaciones.
- `servicios/`: gestor de pedidos y directorio de clientes.
- `util/`: funciones recursivas.
- `docs/`: diagrama de clases UML.
- `main.py`: menú principal.
- `pruebas.py`: pruebas de funcionamiento.
- `Experimento.py`: experimento de rendimiento.
- `ANALISIS.md`: análisis y decisiones de implementación.
- `README.md`: descripción e instrucciones del proyecto.

## Fases del proyecto

- `v1-listas`: nodos, listas enlazadas y recursividad.
- `v2-lineales`: pilas, colas y tablas hash.
- `v3-arboles`: árbol binario de búsqueda y reportes de clientes.

## Consideraciones

Las estructuras de datos fueron implementadas mediante nodos propios, sin utilizar colecciones nativas de Python como almacenamiento de las estructuras, excepto el arreglo permitido para la tabla hash.

La aplicación funciona mediante consola y almacena los datos en memoria durante su ejecución.