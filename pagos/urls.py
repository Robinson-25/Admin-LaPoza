from django.urls import path
from .views import (
    PagoListView,
    PagoDetailView,
    guardar_pago_mp,
)

urlpatterns = [

    path(
        '',
        PagoListView.as_view(),
        name='lista-pagos'
    ),

    path(
        '<int:pk>/',
        PagoDetailView.as_view(),
        name='detalle-pago'
    ),

    path(                         
        'guardar-mp/',
        guardar_pago_mp,
        name='guardar-pago-mp'
    ),

]