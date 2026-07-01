from django.urls import path

from .views import (
    CrearAdministradorView,
    AdminListCreateView,
    AdminDetailView,
    CustomTokenObtainPairView,
)

urlpatterns = [

    path(
        'crear-admin/',
        CrearAdministradorView.as_view(),
        name='crear-admin'
    ),

    path(
        'admins/',
        AdminListCreateView.as_view(),
        name='lista-admins'
    ),

    path(
        'admins/<int:pk>/',
        AdminDetailView.as_view(),
        name='detalle-admin'
    ),

    path(
        "login/",
        CustomTokenObtainPairView.as_view(),
        name="login"
    ),
]