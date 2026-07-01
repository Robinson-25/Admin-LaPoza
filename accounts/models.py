from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import CustomUserManager


class CustomUser(AbstractBaseUser, PermissionsMixin):

    ROLES = (
        ('SUPERADMIN', 'SUPERADMIN'),
        ('ADMIN', 'ADMIN'),
    )

    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)

    rol = models.CharField(
        max_length=20,
        choices=ROLES,
        default='ADMIN'
    )

    activo = models.BooleanField(default=True)

    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'correo'

    REQUIRED_FIELDS = ['nombre']

    def __str__(self):
        return self.nombre