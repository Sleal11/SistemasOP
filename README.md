# 🖥️ Simulador de Planificación de CPU: FIFO, LIFO y Round Robin

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![License](https://img.shields.io/badge/Licencia-MIT-green)
![Materia](https://img.shields.io/badge/Materia-Sistemas%20Operativos-orange)

> Proyecto académico para la materia **Sistemas Operativos** — Implementación y comparación de tres algoritmos clásicos de planificación de procesos de CPU.

---

## 📋 Descripción

Este proyecto simula el comportamiento de tres algoritmos de planificación de CPU utilizando una lista de actividades (procesos) con tiempos de llegada y ráfaga configurables:

| Algoritmo | Descripción |
|-----------|-------------|
| **FIFO** | *First In, First Out* — Atiende los procesos en el orden en que llegaron |
| **LIFO** | *Last In, First Out* — Atiende primero al último proceso en llegar |
| **Round Robin (RR)** | Asigna un *quantum* de tiempo fijo y rota entre procesos de forma circular |

---

## 🎯 Objetivo

Simular y comparar el comportamiento de los tres algoritmos con una lista de actividades identificadas por nombres alfanuméricos (`A`, `B`, ..., `Z`, `A1`, `B1`, ...) donde cada una posee:

| Parámetro | Descripción |
|-----------|-------------|
| `ti` | Tiempo inicial / de llegada del proceso |
| `t` | Tiempo de ejecución (rafaga / *burst*) |
| `Q` | Quantum para Round Robin (configurable) |

Para cada actividad y algoritmo se calculan las siguientes métricas:

| Métrica | Fórmula | Descripción |
|---------|---------|-------------|
| `tf` | — | Tiempo de finalización |
| `T` | `tf - ti` | Tiempo de permanencia total |
| `E` | `T - t` | Tiempo de espera |
| `I` | `t / T` | Índice de rendimiento (eficiencia) |

Además se computan los **promedios de T, E e I** para cada algoritmo y se determina cuál presenta el mejor desempeño global.

---

## 🗂️ Estructura del Proyecto

```
LFFFRR/
├── main.py                  # Punto de entrada principal
├── data.csv                 # Dataset de ejemplo (39 actividades)
├── resultados.txt           # Reporte exportado (generado automáticamente)
├── README.md
├── .gitignore
├── scheduler/               # Módulo principal de algoritmos
│   ├── __init__.py
│   ├── models.py            # Clases Process y AlgorithmResult
│   ├── fifo.py              # Algoritmo FIFO
│   ├── lifo.py              # Algoritmo LIFO
│   ├── round_robin.py       # Algoritmo Round Robin
│   ├── comparator.py        # Comparación y análisis de resultados
│   └── file_io.py           # Lectura de archivos y exportación
└── tests/
    └── test_schedulers.py   # Pruebas unitarias automatizadas
```

---

## ✨ Características

- Implementación de **FIFO**, **LIFO** y **Round Robin** con quantum configurable
- Lectura de procesos desde archivos `.csv`, `.txt` o `.xlsx`
- Ingreso manual de actividades desde consola
- Medición del **tiempo de cálculo** de cada algoritmo en milisegundos y nanosegundos
- **Tabla comparativa** automática entre los tres algoritmos
- Determinación del **mejor algoritmo** según menor tiempo de espera promedio
- Exportación completa de resultados a `resultados.txt`
- **Pruebas unitarias** automatizadas con `unittest`

---

## Requisitos

- **Python 3.8** o superior
- No se requieren dependencias externas para uso con CSV/TXT

Para soporte de archivos `.xlsx` (opcional):

```bash
pip install openpyxl
```

---

## Ejecución

### 1. Ejecutar con el dataset de ejemplo

Procesa el archivo `data.csv` usando un quantum Q = 4:

```bash
python main.py data.csv 4
```

### 2. Ejecutar con menú interactivo

```bash
python main.py
```

El menú permite:
- Procesar el archivo de ejemplo `data.csv`
- Cargar cualquier otro archivo (`.csv`, `.txt`, `.xlsx`)
- Ingresar actividades manualmente desde consola

### 3. Ejecutar las pruebas unitarias

```bash
python -m unittest discover -s tests
```

---

## Ejemplo de Salida

```
========================================================================================
      SIMULADOR DE PLANIFICACIÓN DE CPU: FIFO, LIFO Y ROUND ROBIN (RR)
========================================================================================

>>> ALGORITMO: FIFO (First In First Out)
    Tiempo medido de cálculo: 0.0021 ms (2100 nanosegundos)
----------------------------------------------------------------------------------------
Actividad  | ti (inicial) | t (actividad)  | tf (final)   | T (tf-ti)  | E (T-t)    | I (t/T)
----------------------------------------------------------------------------------------
A          | 2            | 17             | 19           | 17         | 0          | 1.0000
...
PROMEDIOS  | Prom T: 658.3077  | Prom E: 621.5385  | Prom I: 0.1131
```

---

## Dataset de Ejemplo (`data.csv`)

El archivo incluye **39 actividades** (A–Z, A1–M1) con tiempos de llegada y ráfaga variados para probar los tres algoritmos en un escenario realista.

```csv
actividad,ti,t
A,2,17
B,9,47
C,8,14
...
```

---

## Descripción de Algoritmos

### FIFO — First In, First Out
Ordena los procesos según su **tiempo de llegada** (`ti`) y los ejecuta secuencialmente. El primero en llegar es el primero en ser atendido.

### LIFO — Last In, First Out
Usa una **pila (stack)**: a medida que los procesos llegan, el último en llegar es el primero en ejecutarse. Puede generar mayor tiempo de espera para procesos tempranos.

### Round Robin (RR)
Utiliza una **cola circular** y un **quantum Q** configurable. Cada proceso recibe hasta Q unidades de tiempo por turno; si no termina, vuelve al final de la cola. Es el más justo en términos de reparto de CPU.

---

## Autores

- Proyecto desarrollado para la materia **Sistemas Operativos** — Universidad de la República (URU)

---

## Licencia

Este proyecto está bajo la licencia [MIT](https://opensource.org/licenses/MIT).
