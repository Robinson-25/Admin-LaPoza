from django.contrib import admin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nombre',
        'correo',
        'rol',
        'activo'
    )

    list_filter = (
        'rol',
        'activo'
    )

    search_fields = (
        'nombre',
        'correo'
    )