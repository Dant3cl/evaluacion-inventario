from django.contrib import admin
from .models import Categoria, Proveedor, Bodega, Producto, Movimiento

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("sku", "nombre", "categoria", "proveedor", "precio", "stock_actual")
    search_fields = ("sku", "nombre")
    list_filter = ("categoria", "proveedor")

admin.site.register(Categoria)
admin.site.register(Proveedor)
admin.site.register(Bodega)
admin.site.register(Movimiento)