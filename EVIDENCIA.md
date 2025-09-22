# Evidencia de funcionamiento

## 1. API Root
![API Root](evidencia/01_api_root.png)

## 2. Administración
![Admin](evidencia/02_admin.png)

## 3. Creación de datos
- Categoría (POST /api/categorias/)  201  
![Crear categoría](evidencia/03_crear_categoria.png)

- Producto (POST /api/productos/)  201  
![Crear producto](evidencia/04_crear_producto.png)

## 4. Reglas de stock
- ENTRADA 10 (POST /api/movimientos/)  201  
![Entrada OK](evidencia/05_entrada_ok.png)

- SALIDA 999 (debe fallar)  error de validación  
![Salida inválida](evidencia/06_salida_error.png)

## 5. Historial del producto
![Historial](evidencia/07_historial.png)

## 6. Tests
![Tests OK](evidencia/08_tests_ok.png)

## 7. Historial del producto
![Historial](evidencia/07_historial.png)

## 8. Tests
![Tests OK](evidencia/08_tests_ok.png)

## 9. MySQL – Workbench (inventario_db y test_inventario_db)
![MySQL](evidencia/09_mysql.png)
