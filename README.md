# Sistema de Gestión Financiera — TechStore SRL

> Portfolio Project | SQL Server + Python + Power BI

## Descripción del Proyecto

Sistema de gestión financiera para una PyME ficticia de venta de tecnología (TechStore SRL). Está separado en tres módulos que forman un pipeline de datos completo, siendo el Módulo 1 el eje central que conecta los otros dos.

Desarrollado como proyecto de portfolio durante la cursada de la Licenciatura en Inteligencia Artificial y el FP en Administración y Finanzas, integrando conocimientos de bases de datos relacionales, programación en Python y visualización de datos.

| Tecnología | Uso en el proyecto |
|---|---|
| SQL Server Express + SSMS | Motor de base de datos relacional |
| Python 3.11 + pandas + SQLAlchemy | Pipeline de análisis y exportación |
| Power BI Desktop | Dashboard interactivo |

---

## Módulo 1: La Base de Datos

La base de datos fue creada desde cero utilizando reglas de negocio propias del sistema de gestión financiera de una PyME. Una vez diseñada, se creó un diagrama ER para visualizar su estructura y se revisó aplicando las tres formas normales de Codd para optimizar el modelo relacional.

La creación de las tablas se realizó a través de SSMS utilizando SQL Server Express como motor.

### Modelo Relacional — Diagrama ER

El modelo está compuesto por 7 entidades con sus relaciones de integridad referencial:

![erd](https://github.com/user-attachments/assets/4360b2ed-e522-4cc0-ad0b-86a61f25e5d1)


*Figura 1 — Diagrama Entidad-Relación (Crow's Foot) — TechStore SRL*

### Decisiones de Diseño

**Normalización hasta 3FN — Tabla impuestos**

El porcentaje de IVA se extrae a una entidad separada (`impuestos`) para evitar dependencias transitivas que violarían la Tercera Forma Normal. En la tabla `facturas` se almacena tanto la FK al impuesto como el valor calculado al momento de la transacción (`iva_aplicado`), respetando el principio contable de registro histórico: una factura emitida con IVA al 21% debe conservar ese valor aunque la alícuota cambie en el futuro.

**DECIMAL vs FLOAT para valores monetarios**

Todas las columnas que representan dinero usan `DECIMAL(10,2)` en lugar de `FLOAT`. El tipo FLOAT almacena números en formato binario de punto flotante, lo que introduce errores de redondeo inaceptables en contabilidad. DECIMAL garantiza precisión exacta a dos decimales en todas las operaciones.

**CONSTRAINT nombradas en claves foráneas**

Todas las relaciones entre tablas tienen nombres explícitos (`FK_factura_cliente`, `FK_detalle_producto`, etc.) para facilitar el diagnóstico de errores de integridad referencial en sistemas productivos.

### Cardinalidades del Modelo

| Relación | Cardinalidad |
|---|---|
| `clientes` → `facturas` | 1 a N — un cliente puede tener muchas facturas |
| `empleados` → `facturas` | 1 a N — un empleado puede gestionar muchas facturas |
| `impuestos` → `facturas` | 1 a N — un impuesto se aplica en muchas facturas |
| `facturas` → `detalle_factura` | 1 a N — una factura tiene muchos productos |
| `productos` → `detalle_factura` | 1 a N — un producto aparece en muchos detalles |
| `empleados` → `gastos` | 1 a N — un empleado puede tener muchos gastos (opcional) |

---

## Módulo 2: Cargando y Analizando los Datos

Para cargar y analizar los datos se utilizó Python como base. Se instalaron las librerías esenciales: `pandas` para manipular los datos y `SQLAlchemy` para conectarse con la base de datos en SQL Server.

A través del código se cargó información de prueba a las diferentes entidades de la base de datos utilizando `executemany` para inserciones eficientes en lote. En el modelo final, este módulo contaría con un sistema de entrada por `input()` para cargar datos desde consola sin necesidad de modificar el código.

### Conexión a SQL Server

```python
from sqlalchemy import create_engine

engine = create_engine(
    "mssql+pyodbc://localhost\\SQLEXPRESS/TechStore"
    "?driver=SQL+Server&trusted_connection=yes"
)
```

### Análisis con pandas

- Resumen financiero: ingresos totales, gastos totales y beneficio neto
- Agrupación de facturas por estado usando `groupby`
- Ranking de productos más vendidos combinando `groupby` y `merge` entre DataFrames
- Exportación a Excel con múltiples hojas usando `ExcelWriter` y `openpyxl`

---

## Módulo 3: El Informe en Power BI

En este módulo se utilizó Power BI Desktop conectado directamente a la base de datos SQL Server como fuente de datos. Al tratarse de datos de prueba no fue necesario realizar limpieza, y se procedió a verificar el modelado para confirmar que todas las entidades estaban relacionadas correctamente.

Una vez inspeccionadas las relaciones se procedió al armado del informe con un diseño oscuro personalizado.

### Visualizaciones del Dashboard

| Visualización | Tipo | Métrica |
|---|---|---|
| Ingresos Totales | Tarjeta KPI | `SUM(facturas.total)` |
| Gastos Totales | Tarjeta KPI | `SUM(gastos.monto)` |
| Facturas Pendientes | Tarjeta KPI | `COUNT(facturas.id_factura)` |
| Ingresos vs Gastos por Mes | Líneas y columnas | `total / monto` por `fecha_emision` |
| Productos más Vendidos | Barras horizontales | `SUM(detalle_factura.cantidad)` |
| Gastos por Categoría | Gráfico circular | `SUM(gastos.monto)` por `categoria` |

![dashboard](https://github.com/user-attachments/assets/f3de4a39-8530-4e9c-b2bd-5138056aad0d)


*Figura 2 — Dashboard Power BI — TechStore SRL*

---

## ¿Cómo ejecutar el proyecto?

### Requisitos

- SQL Server Express instalado y en ejecución
- Python 3.11 o superior
- Power BI Desktop

### Instalación de dependencias

```bash
pip install pyodbc pandas sqlalchemy openpyxl
```

### Pasos

1. Ejecutar el SQL de creación de tablas en SSMS
2. Poblar la base de datos:
```bash
python datos_prueba.py
```
3. Ejecutar el pipeline de análisis:
```bash
python analisis.py
```
4. Abrir `dashboard.pbix` en Power BI Desktop y actualizar los datos

---

## Estructura de Archivos

```
TechStore/
├── assets/
│   ├── erd.jpg              # Diagrama ER
│   └── dashboard.jpg        # Captura del dashboard
├── conexion.py              # Test de conexión a SQL Server
├── datos_prueba.py          # Inserción de datos ficticios
├── analisis.py              # Pipeline de análisis con pandas
├── reporte_techstore.xlsx   # Reporte exportado
├── dashboard.pbix           # Dashboard Power BI
└── README.md
```
