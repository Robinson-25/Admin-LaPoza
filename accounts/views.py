from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from .models import CustomUser
from .serializers import UserSerializer, CrearAdminSerializer
from .permissions import IsSuperAdmin

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import CustomUser
from .serializers import AdminSerializer, CrearAdminSerializer

from rest_framework_simplejwt.views import TokenObtainPairView
from .token_serializer import CustomTokenObtainPairSerializer




class CrearAdministradorView(APIView):

    permission_classes = [IsSuperAdmin]

    def post(self, request):

        serializer = CrearAdminSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AdminListCreateView(generics.ListCreateAPIView):

    permission_classes = [IsSuperAdmin]

    def get_queryset(self):

        queryset = CustomUser.objects.filter(
            rol="ADMIN"
        )

        busqueda = self.request.query_params.get("busqueda")
        estado = self.request.query_params.get("estado")

        if busqueda:

            queryset = queryset.filter(

                Q(nombre__icontains=busqueda) |
                Q(correo__icontains=busqueda) |
                Q(telefono__icontains=busqueda)

            )

        if estado == "ACTIVO":

            queryset = queryset.filter(
                activo=True
            )

        elif estado == "INACTIVO":

            queryset = queryset.filter(
                activo=False
            )

        return queryset

    def get_serializer_class(self):

        if self.request.method == "POST":
            return CrearAdminSerializer

        return AdminSerializer

class AdminDetailView(generics.RetrieveUpdateDestroyAPIView):

    permission_classes = [IsSuperAdmin]

    serializer_class = AdminSerializer

    queryset = CustomUser.objects.filter(
        rol='ADMIN'
    )

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer