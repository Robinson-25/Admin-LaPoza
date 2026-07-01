from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.exceptions import AuthenticationFailed


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        return super().get_token(user)

    def validate(self, attrs):

        data = super().validate(attrs)

        if not self.user.activo:
            raise AuthenticationFailed(
                "Su cuenta ha sido deshabilitada."
            )

        return data