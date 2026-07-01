from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .serializers import (
    PerfilSerializer,
    CambiarPasswordSerializer
)


class PerfilView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = PerfilSerializer(
            request.user
        )

        return Response(
            serializer.data
        )

    def put(self, request):

        print("ENTRO AL PUT")

        serializer = PerfilSerializer(

            request.user,

            data=request.data,

            partial=True

        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data
            )

        return Response(

            serializer.errors,

            status=status.HTTP_400_BAD_REQUEST

        )

class CambiarPasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request):

        serializer = CambiarPasswordSerializer(
            data=request.data
        )

        if serializer.is_valid():

            user = request.user

            if not user.check_password(

                serializer.validated_data['password_actual']

            ):

                return Response(

                    {

                        "error":

                        "La contraseña actual es incorrecta."

                    },

                    status=400

                )

            if (

                serializer.validated_data['nueva_password']

                !=

                serializer.validated_data['confirmar_password']

            ):

                return Response(

                    {

                        "error":

                        "Las contraseñas no coinciden."

                    },

                    status=400

                )

            user.set_password(

                serializer.validated_data['nueva_password']

            )

            user.save()

            return Response(

                {

                    "mensaje":

                    "Contraseña actualizada correctamente."

                }

            )

        return Response(

            serializer.errors,

            status=400

        )