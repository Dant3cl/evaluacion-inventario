from django.db import models, transaction
from django.core.exceptions import ValidationError
from django.db.models import F
from django.utils import timezone

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    def __str__(self): return self.nombre

class Proveedor(models.Model):
    razon_social = models.CharField(max_length=200)
    rut = models.CharField(max_length=20)
    email = models.EmailField()
    telefono = models.CharField(max_length=30)
    def __str__(self): return f"{self.razon_social} ({self.rut})"

class Bodega(models.Model):
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=200)
    def __str__(self): return self.nombre

class Producto(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="productos")
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name="productos")
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    stock_actual = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.CheckConstraint(check=models.Q(stock_actual__gte=0), name="stock_no_negativo")
        ]
    def __str__(self): return f"{self.nombre} [{self.sku}]"

class Movimiento(models.Model):
    class Tipo(models.TextChoices):
        ENTRADA = "ENTRADA", "Entrada"
        SALIDA  = "SALIDA",  "Salida"
        MERMA   = "MERMA",   "Merma"

    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name="movimientos")
    bodega   = models.ForeignKey(Bodega, on_delete=models.PROTECT, related_name="movimientos")
    tipo     = models.CharField(max_length=10, choices=Tipo.choices)
    cantidad = models.PositiveIntegerField()
    fecha    = models.DateTimeField(default=timezone.now)
    observacion = models.TextField(blank=True, null=True)

    def clean(self):
        if self.cantidad <= 0:
            raise ValidationError("La cantidad debe ser mayor que 0.")

    def save(self, *args, **kwargs):
        self.clean()
        with transaction.atomic():
            prod = Producto.objects.select_for_update().get(pk=self.producto_id)

            # si es edición, revertir efecto anterior
            if self.pk:
                anterior = type(self).objects.select_for_update().get(pk=self.pk)
                if anterior.tipo == self.Tipo.ENTRADA:
                    prod.stock_actual = F("stock_actual") - anterior.cantidad
                else:
                    prod.stock_actual = F("stock_actual") + anterior.cantidad
                prod.save(update_fields=["stock_actual"])
                prod.refresh_from_db(fields=["stock_actual"])

            # aplicar nuevo efecto
            if self.tipo == self.Tipo.ENTRADA:
                prod.stock_actual = F("stock_actual") + self.cantidad
            else:
                if prod.stock_actual < self.cantidad:
                    raise ValidationError("El stock no puede quedar negativo.")
                prod.stock_actual = F("stock_actual") - self.cantidad

            prod.save(update_fields=["stock_actual"])
            prod.refresh_from_db(fields=["stock_actual"])

            if prod.stock_actual < 0:
                raise ValidationError("El stock no puede quedar negativo.")

            super().save(*args, **kwargs)