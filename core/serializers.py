from rest_framework import serializers
from .models import Categoria, Proveedor, Bodega, Producto, Movimiento

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta: model = Categoria; fields = "__all__"

class ProveedorSerializer(serializers.ModelSerializer):
    class Meta: model = Proveedor; fields = "__all__"

class BodegaSerializer(serializers.ModelSerializer):
    class Meta: model = Bodega; fields = "__all__"

class ProductoSerializer(serializers.ModelSerializer):
    class Meta: model = Producto; fields = "__all__"

class MovimientoSerializer(serializers.ModelSerializer):
    class Meta: model = Movimiento; fields = "__all__"
    def validate_cantidad(self, v):
        if v <= 0: raise serializers.ValidationError("La cantidad debe ser mayor que 0.")
        return v
