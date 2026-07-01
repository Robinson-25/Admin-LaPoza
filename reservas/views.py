from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from pagos.models import Pago
from .models import Reserva
from .serializers import ReservaSerializer
import uuid
from rest_framework.response import Response
from rest_framework import status
from datetime import date
from django.db.models import Q

class ReservaListView(generics.ListCreateAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = ReservaSerializer

    def get_queryset(self):

        self.actualizar_reservas_vencidas() 

        queryset = Reserva.objects.all()
   
        busqueda = self.request.query_params.get("busqueda")
        estado = self.request.query_params.get("estado")
        fecha = self.request.query_params.get("fecha")

        if busqueda:

            queryset = queryset.filter(

                Q(codigo_reserva__icontains=busqueda) |
                Q(usuario__nombre__icontains=busqueda) |
                Q(hora__icontains=busqueda) |
                Q(tipo_reserva__icontains=busqueda) |
                Q(estado__icontains=busqueda)

            )

        if estado:

            queryset = queryset.filter(
                estado=estado
            )

        if fecha:

            queryset = queryset.filter(
                fecha=fecha
            ).exclude(
                estado__in=[
                    "Cancelado",
                    "Cancelado por reembolso"
                ]
            )

        return queryset

    def perform_create(self, serializer):

        codigo = f"LP-{uuid.uuid4().hex[:8].upper()}"

        cliente = serializer.validated_data['usuario']

        serializer.save(
            codigo_reserva=codigo,
            nombre_cliente=cliente.nombre,
            correo_cliente=cliente.correo,
            telefono_cliente=cliente.telefono
        )

    def actualizar_reservas_vencidas(self):

        Reserva.objects.filter(
            estado="Pendiente",
            fecha__lt=date.today()
        ).update(
            estado="Cancelado"
        )


class ReservaDetailView(generics.RetrieveUpdateDestroyAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = ReservaSerializer

    queryset = Reserva.objects.all()

    def partial_update(self, request, *args, **kwargs):

        reserva = self.get_object()
        estado = request.data.get("estado")

        # Cancelar
        if estado == "Cancelado":

            if reserva.estado != "Pendiente":

                return Response(
                    {
                        "detail": "Solo una reserva pendiente puede cancelarse."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            reserva.estado = "Cancelado"
            reserva.save()

            data = self.get_serializer(reserva).data
            data["detail"] = "La reserva fue cancelada correctamente."

            return Response(
                data,
                status=status.HTTP_200_OK
            )

        # Reactivar
        if estado == "Pendiente":

            if request.user.rol != "SUPERADMIN":

                return Response(
                    {
                        "detail": "No tiene permisos para reactivar una reserva."
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            if reserva.estado != "Cancelado":

                return Response(
                    {
                        "detail": "Solo puede reactivarse una reserva cancelada."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            existe = Reserva.objects.filter(
                fecha=reserva.fecha,
                hora=reserva.hora
            ).exclude(
                estado__in=[
                    "Cancelado",
                    "Cancelado por reembolso"
                ]
            ).exclude(
                id=reserva.id
            )

            if existe.exists():

                return Response(
                    {
                        "detail": "La hora ya fue reservada por otra persona."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            reserva.estado = "Pendiente"
            reserva.save()

            data = self.get_serializer(reserva).data
            data["detail"] = "La reserva fue reactivada correctamente."

            return Response(
                data,
                status=status.HTTP_200_OK
            )

        return super().partial_update(request, *args, **kwargs)


class ReservasSinPagoView(generics.ListAPIView):

    permission_classes = [IsAuthenticated]

    serializer_class = ReservaSerializer

    def get_queryset(self):

        reservas_con_pago = Pago.objects.values_list(
            'reserva_id',
            flat=True
        )

        return Reserva.objects.exclude(
            id__in=reservas_con_pago
        )