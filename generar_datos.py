import pandas as pd
import numpy as np
import os

os.makedirs('data', exist_ok=True)

# 1. Clientes (35 registros)
ciudades = ['Medellín', 'Bogotá', 'Cali', 'Barranquilla', 'Bucaramanga']
clientes = pd.DataFrame({
    'id_cliente': [f'CLI-{i:03d}' for i in range(1, 36)],
    'nombre': [f'Cliente {i}' for i in range(1, 36)],
    'ciudad': np.random.choice(ciudades, 35),
    'email': [f'cliente{i}@mail.com' for i in range(1, 36)]
})
clientes.to_csv('data/clientes.csv', index=False)

# 2. Productos (24 registros)
categorias = ['Electrónica', 'Hogar', 'Oficina', 'Tecnología']
productos = pd.DataFrame({
    'id_producto': [f'PROD-{i:03d}' for i in range(1, 25)],
    'nombre_producto': [f'Producto {i}' for i in range(1, 25)],
    'categoria': np.random.choice(categorias, 24),
    'precio_unitario': np.random.randint(20000, 500000, 24)
})
productos.to_excel('data/productos.xlsx', index=False)

# 3. Ventas (120 registros)
np.random.seed(42)
ventas = pd.DataFrame({
    'id_venta': [f'VEN-{i:04d}' for i in range(1, 121)],
    'id_cliente': np.random.choice(clientes['id_cliente'], 120),
    'id_producto': np.random.choice(productos['id_producto'], 120),
    'cantidad': np.random.randint(1, 10, 120),
    'fecha': pd.date_range(start='2026-01-01', periods=120, freq='D')
})
ventas.to_csv('data/ventas.csv', index=False)

print("✔ Archivos clientes.csv, productos.xlsx y ventas.csv creados en /data")