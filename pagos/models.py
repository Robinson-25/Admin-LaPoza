from django.db import models
from reservas.models import Reserva


class Pago(models.Model):

    METODOS_PAGO = [

        ('EFECTIVO', 'EFECTIVO'),

        ('TRANSFERENCIA', 'TRANSFERENCIA')

    ]

    ESTADOS = [

        ('PENDIENTE', 'PENDIENTE'),

        ('PAGADO', 'PAGADO'),

        ('REEMBOLSADO', 'REEMBOLSADO')

    ]

    id = models.BigAutoField(
        primary_key=True
    )

    reserva = models.OneToOneField(
        Reserva,
        on_delete=models.CASCADE
    )

    monto = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    metodo_pago = models.CharField(
        max_length=50,
        choices=METODOS_PAGO
    )

    estado = models.CharField(
        max_length=30,
        choices=ESTADOS
    )

    codigo_operacion = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    fecha_pago = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        managed = False

        db_table = 'pagos'

    def __str__(self):

        return f"Pago #{self.id}"