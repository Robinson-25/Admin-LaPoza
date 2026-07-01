from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Q

from pagos.models import Pago
from pagos.serializers import PagoSerializer


class ReportePagosView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        pagos = Pago.objects.exclude(
            estado="PENDIENTE"
        )

        busqueda = request.query_params.get("busqueda")
        metodo = request.query_params.get("metodo")
        fecha = request.query_params.get("fecha")

        if busqueda:
            pagos = pagos.filter(
                Q(reserva__nombre_cliente__icontains=busqueda) |
                Q(reserva__codigo_reserva__icontains=busqueda) |
                Q(metodo_pago__icontains=busqueda) |
                Q(estado__icontains=busqueda)
            )

        if metodo:
            pagos = pagos.filter(
                metodo_pago=metodo
            )

        if fecha:
            pagos = pagos.filter(
                fecha_pago__date=fecha
            )

        serializer = PagoSerializer(
            pagos,
            many=True
        )

        pagados = pagos.filter(
            estado="PAGADO"
        )

        return Response({

            "pagos": serializer.data,

            "resumen": {

                "total_monto": pagados.aggregate(
                    total=Sum("monto")
                )["total"] or 0,

                "total_registros": pagos.count(),

                "pagados": pagados.count(),

                "reembolsados": pagos.filter(
                    estado="REEMBOLSADO"
                ).count()

            }

        })