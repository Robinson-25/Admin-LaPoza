from django.urls import path

from .views import (
    PerfilView,
    CambiarPasswordView
)

urlpatterns = [

    path(
        '',
        PerfilView.as_view()
    ),

    path(
        'cambiar-password/',
        CambiarPasswordView.as_view()
    ),

]