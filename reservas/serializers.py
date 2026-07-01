from datetime import date
from rest_framework import serializers
from .models import Reserva

class ReservaSerializer(serializers.ModelSerializer):

    usuario_nombre = serializers.SerializerMethodField()

    def get_usuario_nombre(self, obj):

        if obj.usuario:
            return obj.usuario.nombre

        return obj.nombre_cliente

    def validate(self, data):

        HORARIOS = [
            "18:00",
            "19:00",
            "20:00",
            "21:00",
            "22:00"
        ]

        if not data.get("usuario"):
            raise serializers.ValidationError({
                "usuario": "Debe seleccionar un cliente."
            })

        if not data.get("fecha"):
            raise serializers.ValidationError({
                "fecha": "Debe seleccionar una fecha."
            })

        if data["fecha"] < date.today():
            raise serializers.ValidationError({
                "fecha": "No puede reservar una fecha anterior a hoy."
            })

        if not data.get("hora"):
            raise serializers.ValidationError({
                "hora": "Debe seleccionar una hora."
            })

        if data["hora"] not in HORARIOS:
            raise serializers.ValidationError({
                "hora": "La hora seleccionada no es válida."
            })

        CANCHAS = [
            "Cancha Grande",
            "Cancha mediana"
        ]

        if data.get("tipo") not in CANCHAS:
            raise serializers.ValidationError({
                "tipo": "Debe seleccionar una cancha válida."
            })

        IMPLEMENTOS_VALIDOS = [
            "balón",
            "camisetas",
            "conos"
        ]

        if data.get("implementos"):

            seleccionados = [
                item.strip()
                for item in data["implementos"].split(",")
            ]

            for implemento in seleccionados:
                if implemento not in IMPLEMENTOS_VALIDOS:
                    raise serializers.ValidationError({
                        "implementos": "Se seleccionó un implemento no válido."
                    })

        
        reserva = Reserva.objects.filter(
            fecha=data["fecha"],
            hora=data["hora"]
        ).exclude(
            estado__in=[
                "Cancelado",
                "Cancelado por reembolso"
            ]
        )

        
        if self.instance:
            reserva = reserva.exclude(id=self.instance.id)

        if reserva.exists():
            raise serializers.ValidationError({
                "hora": "Esa hora ya se encuentra reservada."
            })

        return data

    class Meta:

        model = Reserva

        fields = [
            'id',
            'fecha',
            'hora',
            'codigo_reserva',
            'tipo_reserva',
            'implementos',
            'estado',
            'tipo',
            'nombre_evento',
            'descripcion_evento',
            'usuario',
            'usuario_nombre',
            'nombre_cliente',
            'correo_cliente',
            'telefono_cliente'
        ]

        read_only_fields = [
            'codigo_reserva',
            'usuario_nombre'
        ]

        extra_kwargs = {
        "fecha": {
            "error_messages": {
                "blank": "Debe seleccionar una fecha.",
                "required": "Debe seleccionar una fecha."
            }
        },
        "hora": {
            "error_messages": {
                "blank": "Debe seleccionar una hora.",
                "required": "Debe seleccionar una hora."
            }
        },
        "tipo": {
            "error_messages": {
                "blank": "Debe seleccionar una cancha.",
                "required": "Debe seleccionar una cancha."
            }
        },
        "implementos": {
            "error_messages": {
                "blank": "Debe seleccionar al menos un implemento.",
                "required": "Debe seleccionar al menos un implemento."
            }
        }
    }