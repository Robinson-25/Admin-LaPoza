from rest_framework import serializers
from .models import Cliente
from django.contrib.auth.hashers import make_password


class ClienteSerializer(serializers.ModelSerializer):

    class Meta:

        model = Cliente

        fields = [

            'id',

            'nombre',

            'correo',

            'telefono'

        ]

    def validate_nombre(self, value):

        queryset = Cliente.objects.filter(nombre=value)

        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():

            raise serializers.ValidationError(

                "Ese nombre ya está registrado."

            )

        return value

    def validate_correo(self, value):

        queryset = Cliente.objects.filter(correo=value)

        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():

            raise serializers.ValidationError(

                "Ese correo ya está registrado."

            )

        return value

    def validate_telefono(self, value):

        queryset = Cliente.objects.filter(telefono=value)

        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():

            raise serializers.ValidationError(

                "Ese teléfono ya está registrado."

            )

        return value

    def create(self, validated_data):

        return Cliente.objects.create(

            nombre=validated_data['nombre'],

            correo=validated_data['correo'],

            telefono=validated_data['telefono'],

            tipo_usuario='usuario',

            password=make_password(

                validated_data['telefono']

            )

        )