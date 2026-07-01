from django.db import models
from clientes.models import Cliente


class Reserva(models.Model):

    id = models.BigAutoField(
        primary_key=True
    )

    fecha = models.DateField()

    hora = models.CharField(
        max_length=255
    )

    codigo_reserva = models.CharField(
        max_length=255
    )

    tipo_reserva = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    implementos = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    estado = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    tipo = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    nombre_evento = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    descripcion_evento = models.TextField(
        blank=True,
        null=True
    )

    usuario = models.ForeignKey(
        Cliente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    nombre_cliente = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    correo_cliente = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    telefono_cliente = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    class Meta:

        managed = False

        db_table = 'reservas'

    def __str__(self):

        return self.codigo_reserva