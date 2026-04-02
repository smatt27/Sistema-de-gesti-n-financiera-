import pyodbc 



conexion = pyodbc.connect (
    "DRIVER={SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=TechStore;"
    "Trusted_Connection=yes;"
)

cursor = conexion.cursor()


# Impuestos
impuestos = [
    ('IVA General', 21.00, '2024-01-01'),
    ('IVA Reducido', 10.00, '2024-01-01')
]

cursor.executemany(
    "INSERT INTO impuestos (nombre, porcentaje, fecha_vigencia) VALUES (?, ?, ?)",
    impuestos
)

# Empleados
empleados = [
    ('Ana Garcia', 'Vendedor', 1800.00, '2023-01-15'),
    ('Carlos Lopez', 'Administrador', 2200.00, '2022-06-01')
]

cursor.executemany(
    "INSERT INTO empleados (nombre, cargo, salario, fecha_alta) VALUES (?, ?, ?, ?)",
    empleados
)

# Clientes
clientes = [
     ('Juan Martinez', 'juan@email.com', '12345678A'),
     ('Sofia Ruiz', 'sofia@email.com', '87654321B')
]
cursor.executemany(
    "INSERT INTO clientes (nombre, email, nif) VALUES (?, ?, ?)",
    clientes
)

# Productos
productos = [
    ('Laptop HP', 899.99, 10),
    ('Mouse Logitech', 29.99, 50),
    ('Teclado Mecanico', 79.99, 30)
]

cursor.executemany(
    "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
    productos           
)

# Facturas
facturas = [
    ('2024-01-15', 1, 1, 1, 188.10, 899.99, 1088.09, 'B', 'pagada'),
    ('2024-02-10', 2, 2, 1, 6.30,   29.99,   36.29,  'B', 'pagada'),
    ('2024-03-05', 1, 1, 2, 16.80,  79.99,   96.79,  'B', 'pendiente'),
]
cursor.executemany("""
    INSERT INTO facturas 
        (fecha_emision, id_cliente, id_empleado, id_impuesto, 
         iva_aplicado, subtotal, total, tipo_comprobante, estado)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", facturas)


# Detalle de facturas
detalles = [
    (1, 1, 1, 899.99),
    (2, 2, 1,  29.99),
    (3, 3, 1,  79.99),
]
cursor.executemany("""
    INSERT INTO detalle_factura 
        (id_factura, id_producto, cantidad, precio_unitario)
    VALUES (?, ?, ?, ?)
""", detalles)

# Gastos
gastos = [
    ('Alquiler',   'Local comercial',  800.00, '2024-01-01', 1),
    ('Suministros','Electricidad',       95.00, '2024-01-15', 1),
    ('Marketing',  'Redes sociales',    150.00, '2024-02-01', 2),
]
cursor.executemany("""
    INSERT INTO gastos 
        (categoria, descripcion, monto, fecha, id_empleado)
    VALUES (?, ?, ?, ?, ?)
""", gastos)

conexion.commit()
print("Datos insertados!")
conexion.close()
