from django.db import models


class Cliente(models.Model):

    id = models.BigAutoField(
        primary_key=True
    )

    correo = models.CharField(
        unique=True,
        max_length=255
    )

    google_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    nombre = models.CharField(
        max_length=255
    )

    password = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    telefono = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    tipo_usuario = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    class Meta:

        managed = False

        db_table = 'usuarios'

    def __str__(self):

        return self.nombre