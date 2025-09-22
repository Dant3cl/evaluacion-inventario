from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Categoria, Proveedor, Bodega, Producto, Movimiento

class StockTests(TestCase):
    def setUp(self):
        self.cat = Categoria.objects.create(nombre="General")
        self.prov = Proveedor.objects.create(razon_social="Prov 1", rut="11.111.111-1", email="p @x.com", telefono="123")
        self.bod = Bodega.objects.create(nombre="Central", ubicacion="CL")
        self.prod = Producto.objects.create(sku="SKU1", nombre="Item", categoria=self.cat, proveedor=self.prov, precio=1000, stock_actual=0)

    def test_entrada_suma(self):
        Movimiento.objects.create(producto=self.prod, bodega=self.bod, tipo=Movimiento.Tipo.ENTRADA, cantidad=10)
        self.prod.refresh_from_db()
        self.assertEqual(self.prod.stock_actual, 10)

    def test_salida_sin_stock_falla(self):
        with self.assertRaises(ValidationError):
            Movimiento.objects.create(producto=self.prod, bodega=self.bod, tipo=Movimiento.Tipo.SALIDA, cantidad=1)

    def test_editar_mov_recalcula(self):
        m = Movimiento.objects.create(producto=self.prod, bodega=self.bod, tipo=Movimiento.Tipo.ENTRADA, cantidad=10)
        self.prod.refresh_from_db()
        self.assertEqual(self.prod.stock_actual, 10)
        m.cantidad = 5
        m.save()
        self.prod.refresh_from_db()
        self.assertEqual(self.prod.stock_actual, 5)