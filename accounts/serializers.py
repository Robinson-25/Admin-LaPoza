from rest_framework import serializers
from .models import CustomUser
import re


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'id',
            'nombre',
            'correo',
            'telefono',
            'rol',
            'activo',
            'fecha_creacion'
        ]


class CrearAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'nombre',
            'correo',
            'telefono',
            'password'
        ]

        extra_kwargs = {
        "correo": {
            "validators": []
        }
    }

    def validate_nombre(self, value):

        if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$', value):
            raise serializers.ValidationError(
                "El nombre solo puede contener letras."
            )

        if CustomUser.objects.filter(nombre__iexact=value).exists():
            raise serializers.ValidationError(
                "Ese nombre ya está registrado."
            )

        return value

    def validate_correo(self, value):

        if CustomUser.objects.filter(correo__iexact=value).exists():
            raise serializers.ValidationError(
                "Ese correo ya está registrado."
            )

        return value

    def validate_telefono(self, value):

        if not value.isdigit():
            raise serializers.ValidationError(
                "El teléfono solo puede contener números."
            )

        if len(value) != 9:
            raise serializers.ValidationError(
                "El teléfono debe tener exactamente 9 dígitos."
            )

        if CustomUser.objects.filter(telefono=value).exists():
            raise serializers.ValidationError(
                "Ese teléfono ya está registrado."
            )

        return value

    def validate_password(self, value):

        if len(value) < 8:
            raise serializers.ValidationError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        return value

    def create(self, validated_data):
        return CustomUser.objects.create_user(
            correo=validated_data['correo'],
            password=validated_data['password'],
            nombre=validated_data['nombre'],
            telefono=validated_data['telefono'],
            rol='ADMIN'
        )

class AdminSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = [
            'id',
            'nombre',
            'correo',
            'telefono',
            'activo'
        ]