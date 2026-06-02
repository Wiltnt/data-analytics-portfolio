# Sales Analysis Project (Python + Pandas + Matplotlib)

Análisis exploratorio de datos de ventas usando Python, Pandas y Matplotlib con el dataset **Sample Superstore**. Este proyecto automatiza métricas clave del negocio y genera visualizaciones para toma de decisiones.

---

## Estructura del proyecto

```
DataAnalyticsPortfolio/
│
├── 01-sales-analysis/
│   ├── sales_analysis.py
│   ├── Sample_Superstore.csv
│   ├── ventas_categoria.png
│   ├── ganancia_categoria.png
│   ├── ganancia_region.png
│
└── README.md
```

---

## Objetivos del análisis

Este proyecto busca responder preguntas clave del negocio:

* ¿Cuáles son las ventas totales?
* ¿Cuál es la ganancia total?
* ¿Qué categoría vende más?
* ¿Qué categoría genera más beneficio?
* ¿Qué región es más rentable?
* ¿Cómo se distribuyen las ventas y ganancias?

---

## Tecnologías utilizadas

* Python 3.x
* Pandas (manipulación de datos)
* Matplotlib (visualización)

---

## Dataset

Se utiliza el dataset **Sample_ Superstore**, que contiene información de ventas, clientes, productos, categorías y regiones.

Importante:

* El archivo debe llamarse exactamente:

  ```
  Sample_ Superstore.csv
  ```
* Debe estar en la misma carpeta que `sales_analysis.py`

---

## 🚀 Instalación y ejecución

### 1. Instalar dependencias

```bash
pip install pandas matplotlib
```

### 2. Ir al directorio del proyecto

```bash
cd 01-sales-analysis
```

### 3. Ejecutar el script

```bash
python sales_analysis.py
```

---

## Resultados generados

El script imprime métricas en consola y genera gráficos automáticamente:

### Métricas

* Ventas totales
* Ganancia total
* Cantidad de productos vendidos
* Descuento promedio

### Visualizaciones

* Ventas por categoría
* Ganancia por categoría
* Ganancia por región

---

## Ejemplo de salida

Después de ejecutar el script, se generarán archivos como:

* `ventas_categoria.png`
* `ganancia_categoria.png`
* `ganancia_region.png`

---

## Problemas comunes

### FileNotFoundError

```
FileNotFoundError: Sample_ Superstore.csv
```

✔ Solución:

* Verifica que el archivo esté en la carpeta correcta
* Verifica el nombre exacto (sin errores de espacios)

---

### Error de fechas

Si aparece error en fechas:

* Asegúrate de usar:

```python
pd.to_datetime(df["Order Date"], errors="coerce")
```

---

## Buenas prácticas aplicadas

* Limpieza de datos
* Conversión de tipos de fecha
* Agrupación por categorías y regiones
* Visualización automática de resultados

---

## Próximos pasos del proyecto

* Añadir análisis por mes (time series)
* Crear dashboard interactivo (Plotly / Power BI)
* Publicar en GitHub como portfolio

---

## Autor

Wilver Paulino
Proyecto de práctica de Data Analytics con Python (nivel principiante → intermedio).
