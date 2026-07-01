from rest_framework import serializers
from .models import Pago


class PagoSerializer(serializers.ModelSerializer):

    codigo_reserva = serializers.CharField(
        source='reserva.codigo_reserva',
        read_only=True
    )

    cliente_nombre = serializers.CharField(
        source='reserva.nombre_cliente',
        read_only=True
    )

    def validate(self, data):

        reserva = data["reserva"]

        if reserva.estado != "Pendiente":
            raise serializers.ValidationError({
                "reserva": "Solo se puede pagar una reserva pendiente."
            })

        if Pago.objects.filter(
            reserva=reserva,
            estado="PAGADO"
        ).exists():
            raise serializers.ValidationError({
                "reserva": "Esta reserva ya fue pagada."
            })

        if data["monto"] <= 0:
            raise serializers.ValidationError({
                "monto": "El monto debe ser mayor a cero."
            })

        if (
            data["metodo_pago"] == "TRANSFERENCIA"
            and not data.get("codigo_operacion")
        ):
            raise serializers.ValidationError({
                "codigo_operacion": "Debe ingresar el código de operación."
            })

        return data

    class Meta:

        model = Pago

        fields = [

            'id',

            'reserva',

            'codigo_reserva',

            'cliente_nombre',

            'monto',

            'metodo_pago',

            'estado',

            'codigo_operacion',

            'fecha_pago'

        ]