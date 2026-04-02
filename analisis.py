import pandas as pd
from sqlalchemy import create_engine
from openpyxl import workbook 

engine = create_engine(
    "mssql+pyodbc://localhost\\SQLEXPRESS/TechStore"
    "?driver=SQL+Server&trusted_connection=yes"
)

# Cargar tablas en DataFrames
facturas        = pd.read_sql("SELECT * FROM facturas", engine)
detalle_factura = pd.read_sql("SELECT * FROM detalle_factura", engine)
productos       = pd.read_sql("SELECT * FROM productos", engine)
clientes        = pd.read_sql("SELECT * FROM clientes", engine)
gastos          = pd.read_sql("SELECT * FROM gastos", engine)

print(facturas.head())

# 1. Total de ingresos vs gastos
total_ingresos = facturas['total'].sum() #Se saca el valor total sumando el total de todas las facturas
total_gastos   = gastos['monto'].sum() #Se saca el gasto total sumando todos los montos. 
beneficio      = total_ingresos - total_gastos #Cuando queda en neto. 

#Resumen financiero 
print(f"Ingresos totales:  €{total_ingresos:.2f}")
print(f"Gastos totales:    €{total_gastos:.2f}")
print(f"Beneficio neto:    €{beneficio:.2f}")

# 2. Facturas por estado
print("\nFACTURAS POR ESTADO")
print(facturas.groupby('estado')['total'].sum()) #Se clasifican por estado y se suman. 

# 3. Producto mas vendido
detalle_con_producto = detalle_factura.merge(productos, on='id_producto') #Une dos dataframes y nos muestra la factura con el nombre del producto y no con el ID. 
ventas_por_producto  = detalle_con_producto.groupby('nombre')['cantidad'].sum() 

print("\nVENTAS POR PRODUCTO")
print(ventas_por_producto.sort_values(ascending=False))

# Exportar a Excel
with pd.ExcelWriter('reporte_techstore.xlsx') as writer:   #ExcelWriter maneja la escritura del archivo. With es para garantizar que se cierre y guarde correctamente, 
    facturas.to_excel(writer, sheet_name='Facturas', index=False) 
    gastos.to_excel(writer, sheet_name='Gastos', index=False)
    productos.to_excel(writer, sheet_name='Productos', index=False)
    #to_excel importa el DataFrame a una hoja. sheet_name le da el nombre a de la hoja. El index en falso esta para que pandas no agregue una columna extra con los números de indice de las filas.    
    
    # Resumen financiero
    resumen = pd.DataFrame({
        'Concepto': ['Ingresos totales', 'Gastos totales', 'Beneficio neto'],
        'Importe':  [total_ingresos, total_gastos, beneficio]
    })
    #pd.DataFrame({}) crea una tabla nueva. Las claves del diccionario son las columnas y los valores las filas de esta columna. 
    resumen.to_excel(writer, sheet_name='Resumen', index=False)

print("\nReporte exportado!")

engine.dispose()

