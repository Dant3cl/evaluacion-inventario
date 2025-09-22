from rest_framework import viewsets, decorators, response
from .models import Categoria, Proveedor, Bodega, Producto, Movimiento
from .serializers import (
    CategoriaSerializer, ProveedorSerializer, BodegaSerializer,
    ProductoSerializer, MovimientoSerializer
)

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer

class BodegaViewSet(viewsets.ModelViewSet):
    queryset = Bodega.objects.all()
    serializer_class = BodegaSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    @decorators.action(detail=True, methods=["get"])
    def historial(self, request, pk=None):
        movs = Movimiento.objects.filter(producto_id=pk).order_by("-fecha")
        ser = MovimientoSerializer(movs, many=True)
        return response.Response(ser.data)

class MovimientoViewSet(viewsets.ModelViewSet):
    queryset = Movimiento.objects.all().select_related("producto", "bodega")
    serializer_class = MovimientoSerializer