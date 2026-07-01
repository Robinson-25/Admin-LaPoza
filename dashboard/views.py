from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from reservas.models import Reserva
from pagos.models import Pago

from django.db.models import Sum

from django.db.models import Count

from django.db.models import Sum

from django.db.models import Count

class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        mes = request.GET.get('mes')

        anio = request.GET.get('anio')

        pagos = Pago.objects.all()

        reservas = Reserva.objects.all()

        if mes:

            pagos = pagos.filter(
                fecha_pago__month=mes
            )

            reservas = reservas.filter(
                fecha__month=mes
            )

        if anio:

            pagos = pagos.filter(
                fecha_pago__year=anio
            )

            reservas = reservas.filter(
                fecha__year=anio
            )

        total_usuarios = reservas.values(
            'usuario'
        ).distinct().count()

        total_reservas = reservas.count()

        reservas_pendientes = reservas.filter(
            estado="Pendiente"
        ).count()

        reservas_pagadas = reservas.filter(
            estado="Pagado"
        ).count()

        reservas_canceladas = reservas.filter(
            estado="Cancelado"
        ).count()

        ingresos_totales = pagos.filter(
            estado="PAGADO"
        ).aggregate(
            total=Sum('monto')
        )['total'] or 0

        metodos_pago = pagos.values(
            'metodo_pago'
        ).annotate(
            cantidad=Count('id')
        )

        ingresos_metodo = pagos.filter(
            estado="PAGADO"
        ).values(
            'metodo_pago'
        ).annotate(
            total=Sum('monto')
        )

        reservas_por_fecha = reservas.values(
            'fecha'
        ).annotate(
            cantidad=Count('id')
        ).order_by('fecha')

        return Response({

            "total_usuarios": total_usuarios,

            "total_reservas": total_reservas,

            "reservas_pendientes": reservas_pendientes,

            "reservas_pagadas": reservas_pagadas,

            "reservas_canceladas": reservas_canceladas,

            "ingresos_totales": ingresos_totales,

            'metodos_pago': list(metodos_pago),

            'ingresos_metodo': list(ingresos_metodo),

            'reservas_por_fecha': list(reservas_por_fecha)

        })

        