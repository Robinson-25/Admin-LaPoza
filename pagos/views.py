from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from .models import Pago
from .serializers import PagoSerializer
from rest_framework.decorators import api_view, permission_classes    
from reservas.models import Reserva 


class PagoListView(generics.ListCreateAPIView):

    permission_classes = [IsAuthenticated]
    serializer_class = PagoSerializer

    def get_queryset(self):

        queryset = Pago.objects.all().order_by("-fecha_pago")

        busqueda = self.request.query_params.get("busqueda")
        estado = self.request.query_params.get("estado")
        fecha = self.request.query_params.get("fecha")

        if busqueda:

            queryset = queryset.filter(
                Q(reserva__codigo_reserva__icontains=busqueda) |
                Q(monto__icontains=busqueda) |
                Q(metodo_pago__icontains=busqueda) |
                Q(estado__icontains=busqueda) |
                Q(codigo_operacion__icontains=busqueda)
            )

        if estado:
            queryset = queryset.filter(estado=estado)

        if fecha:
            queryset = queryset.filter(fecha_pago__date=fecha)

        return queryset

    def perform_create(self, serializer):

        pago = serializer.save()

        reserva = pago.reserva
        reserva.estado = "Pagado"
        reserva.save()


class PagoDetailView(generics.RetrieveUpdateDestroyAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = PagoSerializer

    queryset = Pago.objects.all()

    def perform_create(self, serializer):

        pago = serializer.save()

        reserva = pago.reserva

        reserva.estado = "Pagado"

        reserva.save()

    def destroy(self, request, *args, **kwargs):

        pago = self.get_object()

        if pago.estado != "PAGADO":

            return Response(
                {
                    "detail": "Solo un pago pagado puede reembolsarse."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if (
            pago.metodo_pago == "TRANSFERENCIA"
            and request.user.rol != "SUPERADMIN"
        ):

            return Response(
                {
                    "detail": "Solo el SUPERADMIN puede reembolsar pagos por transferencia."
                },
                status=status.HTTP_403_FORBIDDEN
            )

        pago.estado = "REEMBOLSADO"
        pago.save()

        reserva = pago.reserva
        reserva.estado = "Cancelado por reembolso"
        reserva.save()

        return Response(
            {
                "detail": "Pago reembolsado correctamente."
            },
            status=status.HTTP_200_OK
        )

@api_view(["POST"])
@permission_classes([AllowAny])
def guardar_pago_mp(request):
    try:
        codigo_reserva = request.data.get("codigo_reserva")
        monto = request.data.get("monto")
        mp_id = request.data.get("codigo_operacion")

        reserva = Reserva.objects.get(codigo_reserva=codigo_reserva)

        Pago.objects.create(
            reserva=reserva,
            monto=monto,
            metodo_pago="TRANSFERENCIA",
            estado="PAGADO",
            codigo_operacion=str(mp_id)
        )

        reserva.estado = "Pagado"
        reserva.save()

        return Response({"detail": "Pago guardado."}, status=201)

    except Exception as e:
        return Response({"detail": str(e)}, status=400)