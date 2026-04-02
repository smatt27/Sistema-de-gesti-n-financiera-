import pyodbc

conexion = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=TechStore;"
    "Trusted_Connection=yes;"
)

print("Conexión exitosa!")
conexion.close()

