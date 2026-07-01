from django.urls import path
from .views import (
    ReservaListView,
    ReservaDetailView,
    ReservasSinPagoView,
)

urlpatterns = [

    path(
        '',
        ReservaListView.as_view(),
        name='lista-reservas'
    ),

    path(
        '<int:pk>/',
        ReservaDetailView.as_view(),
        name='detalle-reserva'
    ),

    path(
        'sin-pago/',
        ReservasSinPagoView.as_view(),
        name='reservas-sin-pago'
    ),

]