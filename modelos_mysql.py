# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Mensajes(models.Model):
    id = models.BigAutoField(primary_key=True)
    correo = models.CharField(max_length=255, blank=True, null=True)
    mensaje = models.CharField(max_length=255, blank=True, null=True)
    nombres = models.CharField(max_length=255, blank=True, null=True)
    telefono = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'mensajes'


class Reservas(models.Model):
    id = models.BigAutoField(primary_key=True)
    fecha = models.CharField(max_length=255, blank=True, null=True)
    hora = models.CharField(max_length=255, blank=True, null=True)
    codigo_reserva = models.CharField(max_length=255)
    tipo_reserva = models.CharField(max_length=255, blank=True, null=True)
    implementos = models.CharField(max_length=255, blank=True, null=True)
    estado = models.CharField(max_length=255, blank=True, null=True)
    tipo = models.CharField(max_length=255, blank=True, null=True)
    nombre_evento = models.CharField(max_length=255, blank=True, null=True)
    descripcion_evento = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey('Usuarios', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'reservas'


class Usuarios(models.Model):
    id = models.BigAutoField(primary_key=True)
    correo = models.CharField(unique=True, max_length=255)
    google_id = models.CharField(max_length=255, blank=True, null=True)
    nombre = models.CharField(max_length=255)
    password = models.CharField(max_length=255, blank=True, null=True)
    telefono = models.CharField(max_length=255, blank=True, null=True)
    tipo_usuario = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'usuarios'
