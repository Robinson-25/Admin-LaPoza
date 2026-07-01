from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Cliente
from .serializers import ClienteSerializer
from reservas.models import Reserva
from django.db.models import Q

class ClienteListView(generics.ListCreateAPIView):

    permission_classes = [IsAuthenticated]
    serializer_class = ClienteSerializer

    def get_queryset(self):

        queryset = Cliente.objects.filter(
            tipo_usuario="usuario"
        )

        busqueda = self.request.query_params.get("busqueda")

        if busqueda:
            queryset = queryset.filter(
                Q(nombre__icontains=busqueda) |
                Q(correo__icontains=busqueda) |
                Q(telefono__icontains=busqueda)
            )

        return queryset


class ClienteDetailView(generics.RetrieveUpdateDestroyAPIView):

    permission_classes = [IsAuthenticated]
    serializer_class = ClienteSerializer

    def get_queryset(self):

        return Cliente.objects.filter(
            tipo_usuario='usuario'
        )