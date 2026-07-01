from rest_framework import serializers
from django.contrib.auth import get_user_model

Usuario = get_user_model()


class PerfilSerializer(serializers.ModelSerializer):

    class Meta:

        model = Usuario

        fields = [

            'id',

            'nombre',

            'correo',

            'telefono',

            'rol',

            'fecha_creacion'

        ]

class CambiarPasswordSerializer(serializers.Serializer):

    password_actual = serializers.CharField()

    nueva_password = serializers.CharField()

    confirmar_password = serializers.CharField()